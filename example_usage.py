#!/usr/bin/env python3
"""
Ejemplos de uso del sistema Multi-Agente de Claude

Este archivo muestra cómo usar el sistema programáticamente
"""

import os
from dotenv import load_dotenv

from agents import OrchestratorAgent, Task
from utils import GitHelper, TrelloClient


def example_simple_task():
    """Ejemplo básico: Ejecutar una tarea simple"""
    print("\n" + "="*80)
    print("EJEMPLO 1: Tarea Simple")
    print("="*80 + "\n")

    # Cargar variables de entorno
    load_dotenv()

    # Crear orquestador
    orchestrator = OrchestratorAgent()

    # Definir tarea
    task_description = "Crear un sistema de logging estructurado para una aplicación Python"

    # Ejecutar
    results = orchestrator.coordinate(task_description)

    print("\n✅ Tarea completada!")
    return results


def example_code_review():
    """Ejemplo: Revisión de código con git diff"""
    print("\n" + "="*80)
    print("EJEMPLO 2: Code Review con Git Diff")
    print("="*80 + "\n")

    # Cargar variables de entorno
    load_dotenv()

    # Obtener cambios de git
    git_helper = GitHelper(".")

    if not git_helper.has_uncommitted_changes():
        print("⚠️  No hay cambios para revisar. Haz algunos cambios primero.")
        return

    git_diff = git_helper.get_diff()

    print(f"📁 Archivos modificados: {len(git_diff.files_changed)}")
    for file in git_diff.files_changed:
        print(f"   - {file}")

    # Crear orquestador
    orchestrator = OrchestratorAgent()

    # Preparar contexto
    context = {
        "git_diff": git_diff
    }

    # Ejecutar revisión
    task_description = "Revisar cambios de código y verificar calidad"
    results = orchestrator.coordinate(task_description, context)

    # Mostrar veredicto
    verdict = results.get("review", {}).get("verdict", "UNKNOWN")
    print(f"\n📊 Veredicto: {verdict}")

    return results


def example_with_trello():
    """Ejemplo: Desarrollo de tarea desde Trello"""
    print("\n" + "="*80)
    print("EJEMPLO 3: Desarrollo con Integración de Trello")
    print("="*80 + "\n")

    # Cargar variables de entorno
    load_dotenv()

    # Verificar configuración de Trello
    if not os.getenv('TRELLO_API_KEY'):
        print("⚠️  Trello no está configurado. Saltando este ejemplo.")
        return

    # Conectar con Trello
    trello_client = TrelloClient()

    # Obtener tarjetas de una lista (ejemplo: "To Do")
    list_name = os.getenv('TRELLO_LIST_TODO', 'To Do')
    cards = trello_client.get_cards_in_list(list_name)

    if not cards:
        print(f"⚠️  No hay tarjetas en la lista '{list_name}'")
        return

    # Usar la primera tarjeta
    card = cards[0]
    print(f"📋 Procesando tarjeta: {card.name}")
    print(f"   Descripción: {card.description[:100]}...")

    # Crear orquestador
    orchestrator = OrchestratorAgent()

    # Preparar contexto
    context = {
        "trello_card": card
    }

    # Ejecutar tarea
    task_description = f"{card.name}\n\n{card.description}"
    results = orchestrator.coordinate(task_description, context)

    # Agregar comentario a Trello con los resultados
    review_report = results.get("review", {}).get("report", "")

    if review_report:
        print("\n📝 Agregando reporte a Trello...")
        trello_client.add_comment_to_card(
            card.id,
            f"## 🤖 Multi-Agent Analysis\n\n{review_report[:500]}..."
        )

    return results


def example_custom_context():
    """Ejemplo: Tarea con contexto personalizado"""
    print("\n" + "="*80)
    print("EJEMPLO 4: Tarea con Contexto Personalizado")
    print("="*80 + "\n")

    # Cargar variables de entorno
    load_dotenv()

    # Crear orquestador
    orchestrator = OrchestratorAgent()

    # Definir tarea con contexto personalizado
    task_description = "Optimizar rendimiento de API REST"

    context = {
        "requirements": """
        - La API actualmente tiene latencia alta (>2s)
        - Se necesita reducir a <500ms
        - Base de datos: PostgreSQL
        - Framework: FastAPI
        - Carga esperada: 1000 req/s
        """,
        "technologies": ["FastAPI", "PostgreSQL", "Redis", "Asyncio"]
    }

    # Ejecutar
    results = orchestrator.coordinate(task_description, context)

    print("\n✅ Análisis completado!")
    return results


def main():
    """Ejecuta todos los ejemplos"""
    print("\n🤖 EJEMPLOS DE USO - SISTEMA MULTI-AGENTE CLAUDE\n")

    ejemplos = [
        ("1", "Tarea Simple", example_simple_task),
        ("2", "Code Review", example_code_review),
        ("3", "Integración Trello", example_with_trello),
        ("4", "Contexto Personalizado", example_custom_context),
    ]

    print("Ejemplos disponibles:")
    for num, nombre, _ in ejemplos:
        print(f"  {num}. {nombre}")

    print("\nEjecuta un ejemplo específico pasando el número como argumento:")
    print("  python example_usage.py 1")
    print("\nO ejecuta este script sin argumentos para ver este menú.\n")

    # Si se ejecuta sin argumentos, mostrar solo el menú
    import sys
    if len(sys.argv) > 1:
        ejemplo_num = sys.argv[1]
        for num, nombre, func in ejemplos:
            if num == ejemplo_num:
                print(f"\n▶️  Ejecutando: {nombre}\n")
                func()
                return

        print(f"❌ Ejemplo {ejemplo_num} no encontrado")
    else:
        print("💡 Tip: Primero configura tu archivo .env con las API keys necesarias")


if __name__ == "__main__":
    main()
