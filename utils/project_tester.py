"""
Project Tester - Detecta tipo de proyecto y ejecuta tests automáticos
"""

import os
import subprocess
from typing import Dict, List, Optional, Tuple
from pathlib import Path


class ProjectTester:
    """Detecta el tipo de proyecto y ejecuta comandos de testing apropiados"""

    def __init__(self, repo_path: str = "."):
        """
        Inicializa el tester

        Args:
            repo_path: Ruta del proyecto
        """
        self.repo_path = repo_path

    def detect_project_type(self) -> Dict[str, any]:
        """
        Detecta el tipo de proyecto basándose en archivos de configuración

        Returns:
            Dict con información del proyecto:
            {
                'type': 'python' | 'node' | 'java' | 'go' | 'unknown',
                'has_tests': bool,
                'package_manager': 'pip' | 'npm' | 'yarn' | 'maven' | 'gradle' | None,
                'test_framework': str | None
            }
        """
        project_info = {
            'type': 'unknown',
            'has_tests': False,
            'package_manager': None,
            'test_framework': None,
            'install_command': None,
            'test_command': None
        }

        # Python
        if os.path.exists(os.path.join(self.repo_path, 'requirements.txt')) or \
           os.path.exists(os.path.join(self.repo_path, 'setup.py')) or \
           os.path.exists(os.path.join(self.repo_path, 'pyproject.toml')):

            project_info['type'] = 'python'
            project_info['package_manager'] = 'pip'

            # Detectar framework de testing
            if os.path.exists(os.path.join(self.repo_path, 'pytest.ini')) or \
               self._check_file_contains('requirements.txt', 'pytest'):
                project_info['test_framework'] = 'pytest'
                project_info['test_command'] = 'pytest'
            elif self._check_file_contains('requirements.txt', 'unittest'):
                project_info['test_framework'] = 'unittest'
                project_info['test_command'] = 'python -m unittest discover'
            else:
                # Por defecto pytest
                project_info['test_framework'] = 'pytest'
                project_info['test_command'] = 'pytest'

            # Comando de instalación
            if os.path.exists(os.path.join(self.repo_path, 'requirements.txt')):
                project_info['install_command'] = 'pip install -r requirements.txt'

            # Verificar si hay carpeta de tests
            project_info['has_tests'] = os.path.exists(os.path.join(self.repo_path, 'tests')) or \
                                        os.path.exists(os.path.join(self.repo_path, 'test'))

        # Node.js
        elif os.path.exists(os.path.join(self.repo_path, 'package.json')):
            project_info['type'] = 'node'

            # Detectar package manager
            if os.path.exists(os.path.join(self.repo_path, 'yarn.lock')):
                project_info['package_manager'] = 'yarn'
                project_info['install_command'] = 'yarn install'
                project_info['test_command'] = 'yarn test'
            else:
                project_info['package_manager'] = 'npm'
                project_info['install_command'] = 'npm install'
                project_info['test_command'] = 'npm test'

            # Detectar framework
            package_json = self._read_file('package.json')
            if package_json:
                if 'jest' in package_json:
                    project_info['test_framework'] = 'jest'
                elif 'mocha' in package_json:
                    project_info['test_framework'] = 'mocha'
                elif 'vitest' in package_json:
                    project_info['test_framework'] = 'vitest'

            project_info['has_tests'] = 'test' in (package_json or '')

        # Java (Maven)
        elif os.path.exists(os.path.join(self.repo_path, 'pom.xml')):
            project_info['type'] = 'java'
            project_info['package_manager'] = 'maven'
            project_info['install_command'] = 'mvn install -DskipTests'
            project_info['test_command'] = 'mvn test'
            project_info['test_framework'] = 'junit'
            project_info['has_tests'] = os.path.exists(os.path.join(self.repo_path, 'src', 'test'))

        # Java (Gradle)
        elif os.path.exists(os.path.join(self.repo_path, 'build.gradle')) or \
             os.path.exists(os.path.join(self.repo_path, 'build.gradle.kts')):
            project_info['type'] = 'java'
            project_info['package_manager'] = 'gradle'
            project_info['install_command'] = './gradlew build -x test'
            project_info['test_command'] = './gradlew test'
            project_info['test_framework'] = 'junit'
            project_info['has_tests'] = os.path.exists(os.path.join(self.repo_path, 'src', 'test'))

        # Go
        elif os.path.exists(os.path.join(self.repo_path, 'go.mod')):
            project_info['type'] = 'go'
            project_info['package_manager'] = 'go'
            project_info['install_command'] = 'go mod download'
            project_info['test_command'] = 'go test ./...'
            project_info['test_framework'] = 'go test'
            # Go siempre tiene tests si hay archivos _test.go
            project_info['has_tests'] = self._has_files_matching('*_test.go')

        return project_info

    def run_install(self, project_info: Dict = None) -> Tuple[bool, str]:
        """
        Ejecuta el comando de instalación de dependencias

        Args:
            project_info: Info del proyecto (opcional, se detecta automáticamente)

        Returns:
            (success: bool, output: str)
        """
        if project_info is None:
            project_info = self.detect_project_type()

        if not project_info['install_command']:
            return True, "No hay comando de instalación necesario"

        print(f"   📦 Instalando dependencias con: {project_info['install_command']}")

        try:
            result = subprocess.run(
                project_info['install_command'],
                shell=True,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=300  # 5 minutos timeout
            )

            if result.returncode == 0:
                print(f"   ✅ Dependencias instaladas correctamente")
                return True, result.stdout
            else:
                print(f"   ❌ Error instalando dependencias")
                return False, result.stderr

        except subprocess.TimeoutExpired:
            return False, "Timeout: La instalación tardó más de 5 minutos"
        except Exception as e:
            return False, f"Error ejecutando instalación: {str(e)}"

    def run_tests(self, project_info: Dict = None) -> Tuple[bool, str]:
        """
        Ejecuta los tests del proyecto

        Args:
            project_info: Info del proyecto (opcional, se detecta automáticamente)

        Returns:
            (success: bool, output: str)
        """
        if project_info is None:
            project_info = self.detect_project_type()

        if not project_info['test_command']:
            return True, "No hay comando de tests configurado"

        print(f"   🧪 Ejecutando tests con: {project_info['test_command']}")

        try:
            result = subprocess.run(
                project_info['test_command'],
                shell=True,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=600  # 10 minutos timeout
            )

            if result.returncode == 0:
                print(f"   ✅ Tests pasaron correctamente")
                return True, result.stdout
            else:
                print(f"   ❌ Tests fallaron")
                return False, result.stderr

        except subprocess.TimeoutExpired:
            return False, "Timeout: Los tests tardaron más de 10 minutos"
        except Exception as e:
            return False, f"Error ejecutando tests: {str(e)}"

    def run_linter(self, project_info: Dict = None) -> Tuple[bool, str]:
        """
        Ejecuta el linter del proyecto

        Args:
            project_info: Info del proyecto (opcional, se detecta automáticamente)

        Returns:
            (success: bool, output: str)
        """
        if project_info is None:
            project_info = self.detect_project_type()

        linter_commands = {
            'python': 'flake8 . || pylint . || echo "No linter found"',
            'node': 'npm run lint || yarn lint || echo "No linter found"',
            'java': 'mvn checkstyle:check || ./gradlew check || echo "No linter found"',
            'go': 'go vet ./... && golint ./... || echo "No linter found"'
        }

        command = linter_commands.get(project_info['type'])
        if not command:
            return True, "No hay linter configurado para este tipo de proyecto"

        print(f"   🔍 Ejecutando linter...")

        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=300  # 5 minutos timeout
            )

            # Linter puede retornar código de error aunque haya warnings
            # Por eso solo mostramos el output pero no fallamos
            print(f"   📋 Linter completado")
            return True, result.stdout

        except subprocess.TimeoutExpired:
            return False, "Timeout: El linter tardó más de 5 minutos"
        except Exception as e:
            return True, f"Linter no disponible: {str(e)}"

    def _check_file_contains(self, filename: str, text: str) -> bool:
        """Verifica si un archivo contiene un texto"""
        content = self._read_file(filename)
        return text in content if content else False

    def _read_file(self, filename: str) -> Optional[str]:
        """Lee un archivo del proyecto"""
        try:
            with open(os.path.join(self.repo_path, filename), 'r', encoding='utf-8') as f:
                return f.read()
        except Exception:
            return None

    def _has_files_matching(self, pattern: str) -> bool:
        """Verifica si hay archivos que coincidan con un patrón"""
        from glob import glob
        matches = glob(os.path.join(self.repo_path, '**', pattern), recursive=True)
        return len(matches) > 0
