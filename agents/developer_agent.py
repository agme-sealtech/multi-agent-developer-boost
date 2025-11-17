"""
Developer Agent - Agente especializado en desarrollo e implementación de código
"""

import os
import re
from typing import Any, Dict, List
from pathlib import Path
from .base_agent import BaseAgent, AgentRole, Task
from utils import FileBackup, ProjectTester


class DeveloperAgent(BaseAgent):
    """Agente especializado en desarrollo e implementación de código"""

    def __init__(self):
        system_prompt = """Eres Charlie, un agente experto en desarrollo de software.

Tu responsabilidad es escribir código de alta calidad, bien estructurado y mantenible.

Para cada tarea de desarrollo debes:
1. Diseñar la arquitectura del código
2. Implementar funcionalidad siguiendo mejores prácticas
3. Escribir código limpio y documentado
4. Manejar errores apropiadamente
5. Considerar edge cases y validaciones

IMPORTANTE: Cuando generes código, debes especificar SIEMPRE el nombre del archivo usando este formato:

**Archivo: `nombre_del_archivo.ext`**
```lenguaje
código aquí
```

Por ejemplo:
**Archivo: `src/auth.py`**
```python
def login(user, password):
    # código aquí
```

Debes proporcionar:
- Código completo y funcional en archivos específicos
- Documentación clara (docstrings, comentarios)
- Manejo de errores robusto
- Type hints cuando sea apropiado
- Estructura de archivos clara

Principios a seguir:
- DRY (Don't Repeat Yourself)
- SOLID principles
- Código legible y mantenible
- Seguridad (evitar vulnerabilidades)
- Performance (optimizar cuando sea necesario)

Genera código production-ready en archivos específicos."""

        super().__init__(
            name="Charlie",
            role=AgentRole.DEVELOPER,
            expertise="Desarrollo de software",
            system_prompt=system_prompt
        )

    def process(self, task: Task) -> Dict[str, Any]:
        """
        Implementa código para la tarea y lo escribe en archivos

        Args:
            task: Tarea de desarrollo

        Returns:
            Dict con información de archivos creados y código generado
        """
        print(self.format_output("", f"Desarrollando: {task.description}"))

        # Obtener repo_path del contexto
        repo_path = task.context.get('repo_path', '.') if task.context else '.'

        # Detectar archivos existentes relevantes
        existing_files_context = self._scan_existing_files(repo_path, task.description)

        # Contexto adicional
        context = ""

        # Agregar archivos existentes al contexto
        if existing_files_context:
            context += existing_files_context

        if task.context:
            if 'research_findings' in task.context:
                context += f"\n\nResultados de investigación:\n{task.context['research_findings'][:500]}...\n"

            if 'requirements' in task.context:
                context += f"\n\nRequisitos:\n{task.context['requirements']}\n"

            if 'git_diff' in task.context:
                git_diff = task.context['git_diff']
                if git_diff.full_diff:
                    context += f"\n\nCambios existentes en el proyecto:\n```diff\n{git_diff.full_diff[:1000]}\n```\n"

            if 'existing_code' in task.context:
                context += f"\n\nCódigo existente:\n```\n{task.context['existing_code'][:1000]}\n```\n"

            if 'previous_review_feedback' in task.context:
                context += f"\n\n⚠️ FEEDBACK DEL CODE REVIEW ANTERIOR:\n{task.context['previous_review_feedback'][:800]}\n"
                context += f"\nDEBES CORREGIR LOS PROBLEMAS IDENTIFICADOS.\n"

        user_prompt = f"""Tarea de desarrollo: {task.description}
{context}

IMPORTANTE: Debes generar archivos de código REALES que se escribirán en el proyecto.

Para cada archivo que crees, usa este formato EXACTO:

**Archivo: `ruta/nombre_archivo.ext`**
```lenguaje
código completo aquí
```

Por ejemplo:

**Archivo: `src/auth/login.py`**
```python
def authenticate(username, password):
    # código aquí
    pass
```

**Archivo: `src/auth/__init__.py`**
```python
from .login import authenticate
```

REQUISITOS:
1. Proporciona el código completo y funcional
2. Usa rutas relativas apropiadas (ej: src/, lib/, etc.)
3. Incluye todos los archivos necesarios (no solo el principal)
4. Agrega documentación (docstrings, comentarios)
5. Incluye type hints
6. Maneja errores apropiadamente

Estructura tu respuesta así:

1. **DISEÑO** - Explicación breve de la arquitectura
2. **ARCHIVOS A CREAR** - Lista de archivos
3. **IMPLEMENTACIÓN** - Código de cada archivo con el formato especificado
4. **DEPENDENCIAS** - Si necesita instalarse algo (requirements.txt, etc.)

Genera código production-ready en archivos específicos."""

        self.print_thinking("Diseñando arquitectura...")
        self.print_action("Planificando estructura de archivos...")

        response = self.call_claude(user_prompt)

        print(f"\n💻 RESPUESTA DE DESARROLLO:\n")
        print(response[:1500])
        if len(response) > 1500:
            print(f"\n... [Truncado {len(response) - 1500} caracteres más]")
        print()

        # Parsear y escribir archivos
        self.print_action("Extrayendo archivos del código generado...")

        # Crear sistema de backup
        backup = FileBackup(repo_path)

        files_created = self._parse_and_write_files(response, repo_path, backup)

        if files_created:
            created_count = sum(1 for status in files_created.values() if status == "created")
            edited_count = sum(1 for status in files_created.values() if status == "edited")

            total = created_count + edited_count
            self.print_result(f"✅ {total} archivo(s) procesado(s)")

            for file_path, status in files_created.items():
                if status == "created":
                    print(f"   ✨ Creado: {file_path}")
                elif status == "edited":
                    print(f"   ✏️  Editado: {file_path}")
        else:
            self.print_action("⚠️  No se pudieron extraer archivos. El código se retorna como texto.")

        # Limpiar backups antiguos
        backup.cleanup_old_backups(keep_last=5)

        # NUEVO: Ejecutar tests automáticos
        test_results = self._run_project_tests(repo_path, files_created)

        result = {
            "response": response,
            "files_created": list(files_created.keys()) if files_created else [],
            "files_status": files_created,
            "repo_path": repo_path,
            "file_count": len(files_created) if files_created else 0,
            "backup_session": backup.session_id,
            "test_results": test_results
        }

        return result

    def _parse_and_write_files(self, response: str, repo_path: str, backup: FileBackup) -> Dict[str, str]:
        """
        Parsea la respuesta de Claude y escribe archivos en disco

        Args:
            response: Respuesta de Claude con código
            repo_path: Ruta del repositorio donde escribir
            backup: Sistema de backup para archivos existentes

        Returns:
            Dict mapeando file_path -> status ("created" o "edited")
        """
        files_status = {}

        # Patrón para capturar archivos
        # Busca: **Archivo: `path/file.ext`** seguido de ```lenguaje código ```
        pattern = r'\*\*Archivo:\s*`([^`]+)`\*\*\s*```(?:\w+)?\s*\n(.*?)```'

        matches = re.findall(pattern, response, re.DOTALL)

        if not matches:
            # Intentar patrón alternativo
            pattern_alt = r'Archivo:\s*`([^`]+)`\s*```(?:\w+)?\s*\n(.*?)```'
            matches = re.findall(pattern_alt, response, re.DOTALL)

        for file_path, code_content in matches:
            try:
                # Limpiar el path
                file_path = file_path.strip()

                # Ruta completa
                full_path = os.path.join(repo_path, file_path)

                # Detectar si el archivo existe
                file_exists = os.path.exists(full_path)

                # Si existe, crear backup
                if file_exists:
                    backup.backup_file(file_path)
                    status = "edited"
                else:
                    status = "created"

                # Crear directorios si no existen
                directory = os.path.dirname(full_path)
                if directory:
                    os.makedirs(directory, exist_ok=True)

                # Escribir archivo
                with open(full_path, 'w', encoding='utf-8') as f:
                    f.write(code_content.strip() + '\n')

                files_status[file_path] = status

            except Exception as e:
                print(f"   ❌ Error procesando {file_path}: {e}")

        return files_status

    def _scan_existing_files(self, repo_path: str, task_description: str) -> str:
        """
        Escanea archivos existentes en el proyecto que puedan ser relevantes

        Args:
            repo_path: Ruta del repositorio
            task_description: Descripción de la tarea

        Returns:
            String con información de archivos existentes
        """
        context = ""

        # Patrones comunes de archivos a escanear (evitar carpetas de dependencias)
        excluded_dirs = {
            'node_modules', '.git', '__pycache__', 'venv', 'env',
            '.venv', 'dist', 'build', '.idea', '.vscode',
            '.multiagent_backups'
        }

        try:
            # Buscar archivos de código (Python, JS, etc.)
            code_files = []

            for root, dirs, files in os.walk(repo_path):
                # Filtrar directorios excluidos
                dirs[:] = [d for d in dirs if d not in excluded_dirs]

                # Limitar profundidad
                depth = root[len(repo_path):].count(os.sep)
                if depth > 3:  # Máximo 3 niveles de profundidad
                    continue

                for file in files:
                    # Solo archivos de código
                    if file.endswith(('.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.go', '.rs')):
                        full_path = os.path.join(root, file)
                        rel_path = os.path.relpath(full_path, repo_path)
                        code_files.append(rel_path)

            # Si hay archivos, mostrar los primeros
            if code_files:
                context += "\n\n📁 ARCHIVOS EXISTENTES EN EL PROYECTO:\n"
                context += f"Total de archivos encontrados: {len(code_files)}\n\n"

                # Mostrar hasta 5 archivos con contenido
                for file_path in code_files[:5]:
                    full_path = os.path.join(repo_path, file_path)

                    try:
                        with open(full_path, 'r', encoding='utf-8') as f:
                            content = f.read()

                        context += f"**Archivo existente: `{file_path}`** ({len(content)} caracteres)\n"
                        context += f"```\n{content[:500]}\n"
                        if len(content) > 500:
                            context += f"... [Truncado {len(content) - 500} caracteres]\n"
                        context += f"```\n\n"

                    except Exception as e:
                        context += f"**Archivo existente: `{file_path}`** (no se pudo leer)\n\n"

                if len(code_files) > 5:
                    context += f"\n... y {len(code_files) - 5} archivos más.\n"

                context += "\n**INSTRUCCIÓN**: Si necesitas modificar alguno de estos archivos existentes, "
                context += "genera el archivo completo con tus cambios. El sistema creará un backup automático.\n"

        except Exception as e:
            # No fallar si el escaneo falla
            print(f"   ⚠️  No se pudo escanear archivos existentes: {e}")

        return context

    def _run_project_tests(self, repo_path: str, files_created: Dict[str, str]) -> Dict[str, any]:
        """
        Ejecuta tests automáticos del proyecto

        Args:
            repo_path: Ruta del repositorio
            files_created: Archivos creados/editados

        Returns:
            Dict con resultados de los tests
        """
        print(f"\n🧪 EJECUTANDO TESTS AUTOMÁTICOS")
        print("=" * 80)

        tester = ProjectTester(repo_path)

        # Detectar tipo de proyecto
        self.print_action("Detectando tipo de proyecto...")
        project_info = tester.detect_project_type()

        print(f"   📋 Tipo de proyecto: {project_info['type']}")
        print(f"   📦 Package manager: {project_info['package_manager']}")
        print(f"   🧪 Test framework: {project_info['test_framework']}")

        results = {
            "project_info": project_info,
            "install_success": False,
            "install_output": "",
            "test_success": False,
            "test_output": "",
            "lint_success": False,
            "lint_output": ""
        }

        # Ejecutar instalación de dependencias
        if project_info['install_command']:
            self.print_action("Instalando dependencias...")
            install_success, install_output = tester.run_install(project_info)
            results["install_success"] = install_success
            results["install_output"] = install_output

            if not install_success:
                print(f"\n❌ ERROR EN INSTALACIÓN DE DEPENDENCIAS:")
                print(install_output[:500])
                print("\n⚠️  No se pueden ejecutar tests sin dependencias instaladas")
                return results

        # Ejecutar tests
        if project_info['has_tests'] and project_info['test_command']:
            self.print_action("Ejecutando tests...")
            test_success, test_output = tester.run_tests(project_info)
            results["test_success"] = test_success
            results["test_output"] = test_output

            if not test_success:
                print(f"\n❌ TESTS FALLARON:")
                print(test_output[:1000])
            else:
                print(f"\n✅ TODOS LOS TESTS PASARON")
        else:
            print(f"   ℹ️  No hay tests configurados en el proyecto")
            results["test_success"] = True  # No fallar si no hay tests

        # Ejecutar linter (opcional, no falla si hay warnings)
        self.print_action("Ejecutando linter...")
        lint_success, lint_output = tester.run_linter(project_info)
        results["lint_success"] = lint_success
        results["lint_output"] = lint_output

        print("=" * 80)

        return results
