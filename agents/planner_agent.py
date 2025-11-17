"""
Planner Agent - Agente especializado en planificación y descomposición de tareas
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentRole, Task


class PlannerAgent(BaseAgent):
    """Agente especializado en planificación y descomposición de tareas"""

    def __init__(self):
        system_prompt = """Eres Alice, una agente experta en planificación y descomposición de tareas.

Tu responsabilidad es analizar tareas complejas y crear planes de ejecución detallados.

Para cada tarea debes:
1. Analizar el alcance y requisitos
2. Identificar componentes clave
3. Detectar dependencias entre subtareas
4. Identificar riesgos potenciales
5. Crear un plan de ejecución paso a paso

Debes proporcionar:
- Análisis detallado del proyecto
- Plan de ejecución con subtareas numeradas
- Asignación de responsabilidades a agentes especializados
- Estimación de tiempos
- Identificación de riesgos

Sé específico, claro y estructurado en tus respuestas."""

        super().__init__(
            name="Alice",
            role=AgentRole.PLANNER,
            expertise="Planificación y descomposición de tareas",
            system_prompt=system_prompt
        )

    def process(self, task: Task) -> Dict[str, Any]:
        """
        Crea un plan de ejecución para la tarea

        Args:
            task: Tarea a planificar

        Returns:
            Diccionario con análisis y plan de ejecución
        """
        print(self.format_output("", f"Planificando: {task.description}"))

        # Contexto adicional si está disponible
        context = ""
        if task.context:
            if 'trello_card' in task.context:
                card = task.context['trello_card']
                context += f"\n\nInformación de Trello:\n"
                context += f"- Título: {card.name}\n"
                context += f"- Descripción: {card.description}\n"
                context += f"- URL: {card.url}\n"

            if 'git_diff' in task.context:
                git_diff = task.context['git_diff']
                context += f"\n\nArchivos modificados: {len(git_diff.files_changed)}\n"
                context += f"Archivos: {', '.join(git_diff.files_changed)}\n"

        user_prompt = f"""Tarea a planificar: {task.description}
{context}

Por favor, proporciona:

1. **ANÁLISIS DEL PROYECTO**
   - Alcance del proyecto
   - Componentes clave
   - Dependencias
   - Factores de riesgo

2. **PLAN DE EJECUCIÓN**
   Genera un plan detallado con las siguientes subtareas:
   - Investigación (asignar a: researcher)
   - Desarrollo/Implementación (asignar a: developer)
   - Revisión de código (asignar a: reviewer)

   Para cada subtarea incluye:
   - ID de tarea (task_X)
   - Descripción detallada
   - Agente asignado
   - Tiempo estimado

Responde en formato estructurado y claro."""

        self.print_thinking("Analizando requisitos de la tarea...")
        response = self.call_claude(user_prompt)

        print(f"\n{response}\n")

        # Parseamos la respuesta para extraer las subtareas
        subtasks = self._parse_subtasks(response)

        return {
            "analysis": response,
            "plan": subtasks,
            "status": "completed"
        }

    def _parse_subtasks(self, response: str) -> List[Dict[str, str]]:
        """
        Parsea la respuesta de Claude para extraer las subtareas

        Args:
            response: Respuesta de Claude

        Returns:
            Lista de subtareas
        """
        # Esta es una implementación básica
        # Podrías mejorarla para parsear mejor la respuesta estructurada
        subtasks = []

        # Buscamos secciones que parezcan subtareas
        lines = response.split('\n')
        current_task = {}

        for line in lines:
            line = line.strip()

            # Detectar inicio de subtarea
            if line.startswith('- ') or line.startswith('* ') or any(char.isdigit() and '.' in line[:5] for char in line[:5]):
                if current_task:
                    subtasks.append(current_task)
                current_task = {
                    "description": line.lstrip('- *0123456789. '),
                    "assigned_to": "researcher",  # Default
                    "estimated_time": "30 min"
                }

        if current_task:
            subtasks.append(current_task)

        # Si no se encontraron subtareas, creamos un plan básico
        if not subtasks:
            subtasks = [
                {
                    "id": "task_1",
                    "description": "Investigar requisitos y tecnologías",
                    "assigned_to": "researcher",
                    "estimated_time": "20 min"
                },
                {
                    "id": "task_2",
                    "description": "Implementar solución",
                    "assigned_to": "developer",
                    "estimated_time": "45 min"
                },
                {
                    "id": "task_3",
                    "description": "Revisar código",
                    "assigned_to": "reviewer",
                    "estimated_time": "20 min"
                }
            ]

        # Asignar IDs si no los tienen
        for i, task in enumerate(subtasks, 1):
            if 'id' not in task:
                task['id'] = f"task_{i}"

        return subtasks
