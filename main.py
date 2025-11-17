#!/usr/bin/env python3
"""
Claude Multi-Agent System
Sistema de agentes especializados que colaboran para completar tareas complejas

Flujo completo: Planificación -> Investigación -> Desarrollo -> Code Review
Con retry automático cuando el code review falla
"""

import os
import sys
import signal
import argparse
from typing import Optional
from dotenv import load_dotenv

from agents import OrchestratorAgent
from utils import TrelloClient, GitHelper


# Manejador de señal para Ctrl+C
def signal_handler(sig, frame):
    """Maneja la señal de interrupción (Ctrl+C)"""
    print("\n\n" + "="*80)
    print("⚠️  EJECUCIÓN INTERRUMPIDA POR EL USUARIO")
    print("="*80)
    print("\n🛑 El proceso fue cancelado con Ctrl+C")
    print("💡 Puedes reanudar la tarea más tarde ejecutando el comando nuevamente\n")
    sys.exit(0)


def load_environment():
    """Carga y valida variables de entorno"""
    load_dotenv()

    if not os.getenv('ANTHROPIC_API_KEY'):
        print("❌ Error: ANTHROPIC_API_KEY no está configurada")
        print("\n💡 Pasos para configurar:")
        print("   1. Copia .env.example a .env")
        print("   2. Edita .env y agrega tu API key de Anthropic")
        print("   3. Obtén tu API key en: https://console.anthropic.com/")
        sys.exit(1)


def process_trello_task(trello_card_id: str, max_retries: int = 2, repo_path: str = "."):
    """
    Procesa una tarea completa desde Trello ejecutando el flujo completo de agentes

    Flujo:
    1. Planificación (Alice)
    2. Investigación (Bob)
    3. Desarrollo (Charlie)
    4. Code Review (Diana)

    Si el code review es REJECTED, reinicia el flujo hasta max_retries

    Args:
        trello_card_id: ID de la tarjeta de Trello
        max_retries: Número máximo de reintentos si falla el code review
        repo_path: Ruta al repositorio Git
    """
    print("\n🚀 Iniciando Procesamiento de Tarea de Trello\n")
    print("="*80)

    # Verificar configuración de Trello
    if not os.getenv('TRELLO_API_KEY') or not os.getenv('TRELLO_API_TOKEN'):
        print("❌ Error: Credenciales de Trello no configuradas")
        print("\n💡 Configura en .env:")
        print("   TRELLO_API_KEY=tu_api_key")
        print("   TRELLO_API_TOKEN=tu_token")
        print("\n📚 Más info: README.md")
        sys.exit(1)

    # Obtener información de Trello
    try:
        print("🔍 Conectando con Trello...")
        trello_client = TrelloClient()
        trello_card = trello_client.get_card_by_id(trello_card_id)

        if not trello_card:
            print(f"❌ No se pudo obtener la tarjeta con ID: {trello_card_id}")
            sys.exit(1)

        print(f"✅ Tarjeta cargada exitosamente\n")
        print(f"📋 Título: {trello_card.name}")
        print(f"📝 Descripción: {trello_card.description[:200]}...")
        print(f"📍 Lista actual: {trello_card.list_name}")
        print(f"🔗 URL: {trello_card.url}")
        print("="*80 + "\n")

    except Exception as e:
        print(f"❌ Error al conectar con Trello: {e}")
        sys.exit(1)

    # Obtener contexto de Git si hay cambios
    git_diff = None
    git_helper = GitHelper(repo_path)

    if git_helper.has_uncommitted_changes():
        print("📂 Se detectaron cambios en el repositorio Git")
        git_diff = git_helper.get_diff()
        print(f"✅ {len(git_diff.files_changed)} archivos modificados:")
        for file in git_diff.files_changed[:5]:  # Mostrar max 5 archivos
            print(f"   - {file}")
        if len(git_diff.files_changed) > 5:
            print(f"   ... y {len(git_diff.files_changed) - 5} más")
        print()

    # Preparar contexto para el orquestador
    context = {
        "trello_card": trello_card,
        "repo_path": repo_path
    }

    if git_diff:
        context["git_diff"] = git_diff

    # Construir descripción de la tarea
    task_description = f"""{trello_card.name}

{trello_card.description}

OBJETIVO: Implementar esta funcionalidad siguiendo las mejores prácticas de desarrollo."""

    # Ejecutar el flujo completo con el orquestador
    print("🎼 Iniciando orquestación de agentes...\n")

    orchestrator = OrchestratorAgent(max_retries=max_retries)
    results = orchestrator.coordinate(task_description, context)

    # Obtener resumen de ejecución
    summary = orchestrator.get_execution_summary()

    # Actualizar Trello con los resultados
    print("\n📝 Actualizando Trello...")

    try:
        # Preparar reporte para Trello
        review_report = results.get("review", {}).get("report", "")
        verdict = results.get("review", {}).get("verdict", "UNKNOWN")

        trello_comment = f"""## 🤖 Multi-Agent System - Reporte de Ejecución

**Iteraciones totales:** {summary['total_iterations']}
**Reintentos:** {summary['retries']}
**Veredicto final:** {verdict}

---

### 📋 Fase de Planificación
Completada por Alice (Planner)

### 🔬 Fase de Investigación
Completada por Bob (Researcher)

### 💻 Fase de Desarrollo
Completada por Charlie (Developer)

### 🔍 Fase de Code Review
{review_report[:1000]}

---

*Generado automáticamente por Claude Multi-Agent System*
"""

        # Agregar comentario
        trello_client.add_comment_to_card(trello_card.id, trello_comment)
        print("✅ Comentario agregado a la tarjeta")

        # Mover tarjeta según el veredicto
        if verdict == "APPROVED":
            target_list = os.getenv('TRELLO_LIST_READY_TO_MERGE', 'Ready to Merge')
            trello_client.move_card_to_list(trello_card.id, target_list)
            print(f"✅ Tarjeta movida a '{target_list}'")

        elif verdict == "REJECTED":
            target_list = os.getenv('TRELLO_LIST_REWORK', 'Rework')
            trello_client.move_card_to_list(trello_card.id, target_list)
            print(f"⚠️  Tarjeta movida a '{target_list}'")

        else:  # APPROVED_WITH_COMMENTS
            print(f"ℹ️  Tarjeta permanece en '{trello_card.list_name}'")

    except Exception as e:
        print(f"⚠️  Error al actualizar Trello: {e}")
        print("El proceso se completó pero no se pudo actualizar Trello")

    # Resumen final
    print("\n" + "="*80)
    print("✨ PROCESO COMPLETADO")
    print("="*80)
    print(f"✅ Éxito: {summary['success']}")
    print(f"🔢 Iteraciones: {summary['total_iterations']}")
    print(f"📊 Veredicto: {verdict}")
    print("="*80 + "\n")

    return results


def run_custom_task(task_description: str, max_retries: int = 2, repo_path: str = "."):
    """
    Ejecuta una tarea personalizada sin Trello

    Args:
        task_description: Descripción de la tarea a ejecutar
        max_retries: Número máximo de reintentos
        repo_path: Ruta al repositorio
    """
    print("\n🚀 Iniciando Tarea Personalizada\n")
    print("="*80)
    print(f"📋 Tarea: {task_description}")
    print("="*80 + "\n")

    # Obtener contexto de Git si hay cambios
    git_diff = None
    git_helper = GitHelper(repo_path)

    if git_helper.has_uncommitted_changes():
        print("📂 Se detectaron cambios en el repositorio Git")
        git_diff = git_helper.get_diff()
        print(f"✅ {len(git_diff.files_changed)} archivos modificados\n")

    # Preparar contexto
    context = {"repo_path": repo_path}
    if git_diff:
        context["git_diff"] = git_diff

    # Ejecutar orquestador
    orchestrator = OrchestratorAgent(max_retries=max_retries)
    results = orchestrator.coordinate(task_description, context)

    # Resumen
    summary = orchestrator.get_execution_summary()
    verdict = results.get("review", {}).get("verdict", "UNKNOWN")

    print("\n" + "="*80)
    print("✨ PROCESO COMPLETADO")
    print("="*80)
    print(f"✅ Éxito: {summary['success']}")
    print(f"🔢 Iteraciones: {summary['total_iterations']}")
    print(f"📊 Veredicto: {verdict}")
    print("="*80 + "\n")

    return results


def main():
    """Punto de entrada principal"""
    # Registrar manejador de Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)

    parser = argparse.ArgumentParser(
        description="Sistema Multi-Agente de Claude - Flujo Completo de Desarrollo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:

  # Procesar tarea desde Trello
  python main.py --trello-card ABC123

  # Procesar con más reintentos
  python main.py --trello-card ABC123 --max-retries 3

  # Tarea personalizada sin Trello
  python main.py --task "Implementar autenticación JWT"

  # Especificar repositorio
  python main.py --trello-card ABC123 --repo /path/to/repo

Flujo ejecutado:
  1. 📋 Planificación (Alice)
  2. 🔬 Investigación (Bob)
  3. 💻 Desarrollo (Charlie)
  4. 🔍 Code Review (Diana)

Si el code review es REJECTED, el flujo se reinicia automáticamente.
        """
    )

    parser.add_argument(
        "--trello-card",
        help="ID de la tarjeta de Trello a procesar"
    )

    parser.add_argument(
        "--task",
        help="Descripción de tarea personalizada (sin Trello)"
    )

    parser.add_argument(
        "--max-retries",
        type=int,
        default=2,
        help="Número máximo de reintentos si falla el code review (default: 2)"
    )

    parser.add_argument(
        "--repo",
        default=".",
        help="Ruta al repositorio Git (default: directorio actual)"
    )

    args = parser.parse_args()

    # Cargar environment
    load_environment()

    # Validar que se proporcione una opción
    if not args.trello_card and not args.task:
        parser.print_help()
        print("\n❌ Error: Debes proporcionar --trello-card o --task")
        sys.exit(1)

    # Ejecutar según el modo
    if args.trello_card:
        process_trello_task(
            trello_card_id=args.trello_card,
            max_retries=args.max_retries,
            repo_path=args.repo
        )
    else:
        run_custom_task(
            task_description=args.task,
            max_retries=args.max_retries,
            repo_path=args.repo
        )


if __name__ == "__main__":
    main()
