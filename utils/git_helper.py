"""
Git Helper Utilities
Funciones para interactuar con Git y obtener información de cambios
"""

import subprocess
import os
from typing import Optional, Dict, List
from dataclasses import dataclass


@dataclass
class GitDiff:
    """Representa un diff de Git"""
    staged: str
    unstaged: str
    full_diff: str
    files_changed: List[str]
    stats: str


class GitHelper:
    """Utilidades para trabajar con Git"""

    def __init__(self, repo_path: str = "."):
        """
        Inicializa el helper de Git

        Args:
            repo_path: Ruta al repositorio Git
        """
        self.repo_path = repo_path

    def _run_git_command(self, command: List[str]) -> Optional[str]:
        """
        Ejecuta un comando de Git

        Args:
            command: Lista con el comando y sus argumentos

        Returns:
            Output del comando o None si hay error
        """
        try:
            result = subprocess.run(
                ['git'] + command,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            return result.stdout.strip() if result.returncode == 0 else None
        except Exception as e:
            print(f"Error ejecutando comando git: {e}")
            return None

    def get_current_branch(self) -> Optional[str]:
        """
        Obtiene el nombre de la rama actual

        Returns:
            Nombre de la rama o None
        """
        return self._run_git_command(['branch', '--show-current'])

    def get_diff(self, staged_only: bool = False, include_untracked: bool = False) -> Optional[GitDiff]:
        """
        Obtiene el diff de cambios

        Args:
            staged_only: Solo obtener cambios en staging
            include_untracked: Incluir archivos sin seguimiento

        Returns:
            GitDiff con la información de cambios
        """
        # Diff de cambios staged
        staged = self._run_git_command(['diff', '--cached']) or ""

        # Diff de cambios unstaged
        unstaged = self._run_git_command(['diff']) or ""

        # Diff completo
        if staged_only:
            full_diff = staged
        else:
            full_diff = staged + "\n" + unstaged

        # Archivos modificados
        files_changed = []

        # Archivos staged
        staged_files = self._run_git_command(['diff', '--cached', '--name-only'])
        if staged_files:
            files_changed.extend(staged_files.split('\n'))

        # Archivos unstaged
        if not staged_only:
            unstaged_files = self._run_git_command(['diff', '--name-only'])
            if unstaged_files:
                files_changed.extend(unstaged_files.split('\n'))

        # Archivos sin seguimiento
        if include_untracked:
            untracked = self._run_git_command(['ls-files', '--others', '--exclude-standard'])
            if untracked:
                files_changed.extend(untracked.split('\n'))

        files_changed = list(set(filter(None, files_changed)))

        # Estadísticas
        stats = self._run_git_command(['diff', '--stat']) or ""

        return GitDiff(
            staged=staged,
            unstaged=unstaged,
            full_diff=full_diff,
            files_changed=files_changed,
            stats=stats
        )

    def get_commit_diff(self, commit_ref: str = "HEAD") -> Optional[str]:
        """
        Obtiene el diff de un commit específico

        Args:
            commit_ref: Referencia del commit (default: HEAD)

        Returns:
            Diff del commit
        """
        return self._run_git_command(['show', commit_ref])

    def get_branch_diff(self, base_branch: str = "main") -> Optional[str]:
        """
        Obtiene el diff entre la rama actual y una rama base

        Args:
            base_branch: Rama base para comparar (default: main)

        Returns:
            Diff entre ramas
        """
        current_branch = self.get_current_branch()
        if not current_branch:
            return None

        return self._run_git_command(['diff', f"{base_branch}...{current_branch}"])

    def get_file_content(self, file_path: str, ref: str = "HEAD") -> Optional[str]:
        """
        Obtiene el contenido de un archivo en un ref específico

        Args:
            file_path: Ruta del archivo
            ref: Referencia (commit, branch, etc.)

        Returns:
            Contenido del archivo
        """
        return self._run_git_command(['show', f"{ref}:{file_path}"])

    def get_status(self) -> Optional[str]:
        """
        Obtiene el status del repositorio

        Returns:
            Output de git status
        """
        return self._run_git_command(['status'])

    def get_recent_commits(self, count: int = 5) -> Optional[str]:
        """
        Obtiene los commits recientes

        Args:
            count: Número de commits a obtener

        Returns:
            Log de commits
        """
        return self._run_git_command(['log', f'-{count}', '--oneline', '--decorate'])

    def has_uncommitted_changes(self) -> bool:
        """
        Verifica si hay cambios sin commitear

        Returns:
            True si hay cambios, False en caso contrario
        """
        status = self._run_git_command(['status', '--porcelain'])
        return bool(status)

    def get_changed_files_between_commits(self, commit1: str, commit2: str = "HEAD") -> List[str]:
        """
        Obtiene los archivos modificados entre dos commits

        Args:
            commit1: Primer commit
            commit2: Segundo commit (default: HEAD)

        Returns:
            Lista de archivos modificados
        """
        result = self._run_git_command(['diff', '--name-only', commit1, commit2])
        return result.split('\n') if result else []

    def create_branch(self, branch_name: str, base_branch: str = None) -> bool:
        """
        Crea una nueva rama

        Args:
            branch_name: Nombre de la nueva rama
            base_branch: Rama base (opcional, usa la actual si no se especifica)

        Returns:
            True si se creó exitosamente
        """
        try:
            if base_branch:
                result = self._run_git_command(['checkout', '-b', branch_name, base_branch])
            else:
                result = self._run_git_command(['checkout', '-b', branch_name])

            return result is not None
        except Exception as e:
            print(f"❌ Error creando branch: {e}")
            return False

    def checkout_branch(self, branch_name: str) -> bool:
        """
        Cambia a una rama existente

        Args:
            branch_name: Nombre de la rama

        Returns:
            True si cambió exitosamente
        """
        result = self._run_git_command(['checkout', branch_name])
        return result is not None

    def add_files(self, files: List[str] = None) -> bool:
        """
        Agrega archivos al staging area

        Args:
            files: Lista de archivos (None para agregar todos)

        Returns:
            True si agregó exitosamente
        """
        if files is None:
            result = self._run_git_command(['add', '.'])
        else:
            result = self._run_git_command(['add'] + files)

        return result is not None

    def commit(self, message: str, files: List[str] = None) -> bool:
        """
        Crea un commit

        Args:
            message: Mensaje del commit
            files: Archivos a incluir (None para usar staging actual)

        Returns:
            True si se creó exitosamente
        """
        if files:
            self.add_files(files)

        result = self._run_git_command(['commit', '-m', message])
        return result is not None

    def push(self, branch_name: str = None, set_upstream: bool = True) -> bool:
        """
        Hace push de una rama al remoto

        Args:
            branch_name: Nombre de la rama (None para la actual)
            set_upstream: Si debe configurar upstream

        Returns:
            True si hizo push exitosamente
        """
        if branch_name is None:
            branch_name = self.get_current_branch()

        if not branch_name:
            return False

        if set_upstream:
            result = self._run_git_command(['push', '-u', 'origin', branch_name])
        else:
            result = self._run_git_command(['push', 'origin', branch_name])

        return result is not None

    def generate_branch_name(self, task_description: str, ticket_id: str = None) -> str:
        """
        Genera un nombre de branch a partir de la descripción de tarea

        Args:
            task_description: Descripción de la tarea
            ticket_id: ID del ticket (opcional)

        Returns:
            Nombre de branch formateado
        """
        # Limpiar descripción
        clean_desc = task_description.lower()
        clean_desc = clean_desc[:50]  # Limitar longitud

        # Reemplazar caracteres no válidos
        import re
        clean_desc = re.sub(r'[^a-z0-9\s-]', '', clean_desc)
        clean_desc = re.sub(r'\s+', '-', clean_desc.strip())
        clean_desc = re.sub(r'-+', '-', clean_desc)

        # Determinar prefijo basado en palabras clave
        prefix = "feature"
        if any(word in task_description.lower() for word in ['fix', 'bug', 'error', 'corregir']):
            prefix = "fix"
        elif any(word in task_description.lower() for word in ['refactor', 'refactorizar', 'mejorar']):
            prefix = "refactor"
        elif any(word in task_description.lower() for word in ['docs', 'documentacion', 'readme']):
            prefix = "docs"

        # Construir nombre
        if ticket_id:
            return f"{prefix}/{ticket_id}-{clean_desc}"
        else:
            return f"{prefix}/{clean_desc}"

    def generate_conventional_commit_message(self, task_description: str, files_created: List[str] = None, ticket_id: str = None) -> str:
        """
        Genera un mensaje de commit siguiendo Conventional Commits

        Args:
            task_description: Descripción de la tarea
            files_created: Lista de archivos creados/editados
            ticket_id: ID del ticket (opcional)

        Returns:
            Mensaje de commit formateado
        """
        # Determinar tipo de commit
        commit_type = "feat"
        if any(word in task_description.lower() for word in ['fix', 'bug', 'error', 'corregir']):
            commit_type = "fix"
        elif any(word in task_description.lower() for word in ['refactor', 'refactorizar']):
            commit_type = "refactor"
        elif any(word in task_description.lower() for word in ['docs', 'documentacion']):
            commit_type = "docs"
        elif any(word in task_description.lower() for word in ['test', 'testing', 'prueba']):
            commit_type = "test"
        elif any(word in task_description.lower() for word in ['style', 'formato']):
            commit_type = "style"

        # Limpiar descripción para el mensaje
        clean_desc = task_description.strip()
        if len(clean_desc) > 72:
            clean_desc = clean_desc[:69] + "..."

        # Construir mensaje base
        message = f"{commit_type}: {clean_desc}"

        # Agregar body con detalles
        body_parts = []

        if files_created:
            body_parts.append("\nArchivos modificados:")
            for file in files_created[:10]:  # Limitar a 10 archivos
                body_parts.append(f"- {file}")

        if ticket_id:
            body_parts.append(f"\nRefs: {ticket_id}")

        if body_parts:
            message += "\n" + "\n".join(body_parts)

        # Agregar footer
        message += "\n\n🤖 Generated with Claude Multi-Agent System"

        return message
