"""
File Backup Utilities
Sistema de backup para archivos antes de editar/sobrescribir
"""

import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict


class FileBackup:
    """Gestiona backups de archivos antes de modificaciones"""

    def __init__(self, repo_path: str = "."):
        """
        Inicializa el sistema de backup

        Args:
            repo_path: Ruta del repositorio
        """
        self.repo_path = repo_path
        self.backup_dir = os.path.join(repo_path, ".multiagent_backups")
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    def backup_file(self, file_path: str) -> Optional[str]:
        """
        Crea un backup de un archivo

        Args:
            file_path: Ruta relativa del archivo desde repo_path

        Returns:
            Ruta del archivo de backup o None si falla
        """
        full_path = os.path.join(self.repo_path, file_path)

        # Verificar que el archivo existe
        if not os.path.exists(full_path):
            return None

        try:
            # Crear directorio de backup si no existe
            os.makedirs(self.backup_dir, exist_ok=True)

            # Crear estructura de directorios en backup
            file_dir = os.path.dirname(file_path)
            if file_dir:
                backup_subdir = os.path.join(self.backup_dir, self.session_id, file_dir)
                os.makedirs(backup_subdir, exist_ok=True)
            else:
                backup_subdir = os.path.join(self.backup_dir, self.session_id)
                os.makedirs(backup_subdir, exist_ok=True)

            # Nombre del archivo de backup
            file_name = os.path.basename(file_path)
            backup_path = os.path.join(backup_subdir, file_name)

            # Copiar archivo
            shutil.copy2(full_path, backup_path)

            print(f"   💾 Backup creado: {file_path}")
            return backup_path

        except Exception as e:
            print(f"   ⚠️  Error creando backup de {file_path}: {e}")
            return None

    def backup_files(self, file_paths: List[str]) -> Dict[str, str]:
        """
        Crea backups de múltiples archivos

        Args:
            file_paths: Lista de rutas de archivos

        Returns:
            Dict mapeando file_path -> backup_path
        """
        backups = {}
        for file_path in file_paths:
            backup_path = self.backup_file(file_path)
            if backup_path:
                backups[file_path] = backup_path

        return backups

    def restore_file(self, file_path: str, backup_path: str) -> bool:
        """
        Restaura un archivo desde su backup

        Args:
            file_path: Ruta relativa del archivo
            backup_path: Ruta del backup

        Returns:
            True si se restauró exitosamente
        """
        try:
            full_path = os.path.join(self.repo_path, file_path)
            shutil.copy2(backup_path, full_path)
            print(f"   ♻️  Restaurado: {file_path}")
            return True
        except Exception as e:
            print(f"   ❌ Error restaurando {file_path}: {e}")
            return False

    def list_backup_sessions(self) -> List[str]:
        """
        Lista todas las sesiones de backup disponibles

        Returns:
            Lista de IDs de sesión
        """
        if not os.path.exists(self.backup_dir):
            return []

        sessions = []
        for item in os.listdir(self.backup_dir):
            item_path = os.path.join(self.backup_dir, item)
            if os.path.isdir(item_path):
                sessions.append(item)

        return sorted(sessions, reverse=True)

    def cleanup_old_backups(self, keep_last: int = 5):
        """
        Limpia backups antiguos, manteniendo solo los más recientes

        Args:
            keep_last: Número de sesiones a mantener
        """
        sessions = self.list_backup_sessions()

        if len(sessions) <= keep_last:
            return

        # Eliminar sesiones antiguas
        for session in sessions[keep_last:]:
            session_path = os.path.join(self.backup_dir, session)
            try:
                shutil.rmtree(session_path)
                print(f"   🗑️  Backup antiguo eliminado: {session}")
            except Exception as e:
                print(f"   ⚠️  Error eliminando backup {session}: {e}")

    def get_session_dir(self) -> str:
        """Retorna el directorio de la sesión actual"""
        return os.path.join(self.backup_dir, self.session_id)
