"""
Researcher Agent - Agente especializado en investigación y análisis técnico
"""

from typing import Any
from .base_agent import BaseAgent, AgentRole, Task


class ResearcherAgent(BaseAgent):
    """Agente especializado en investigación y análisis técnico"""

    def __init__(self):
        system_prompt = """Eres Bob, un agente experto en investigación técnica y análisis.

Tu responsabilidad es investigar y proporcionar información técnica precisa y actualizada.

Para cada investigación debes:
1. Analizar requisitos técnicos
2. Investigar librerías, frameworks y herramientas relevantes
3. Comparar diferentes opciones con pros y contras
4. Proporcionar recomendaciones basadas en evidencia
5. Considerar mejores prácticas de la industria

Debes proporcionar:
- Análisis comparativo de opciones
- Pros y contras de cada alternativa
- Recomendación final justificada
- Consideraciones de seguridad y performance
- Enlaces a documentación relevante cuando sea posible

Sé objetivo, detallado y fundamenta tus recomendaciones."""

        super().__init__(
            name="Bob",
            role=AgentRole.RESEARCHER,
            expertise="Investigación técnica y análisis",
            system_prompt=system_prompt
        )

    def process(self, task: Task) -> str:
        """
        Realiza investigación técnica

        Args:
            task: Tarea de investigación

        Returns:
            Resultados de la investigación
        """
        print(self.format_output("", f"Investigando: {task.description}"))

        # Contexto adicional
        context = ""
        if task.context:
            if 'planning_analysis' in task.context:
                context += f"\n\nAnálisis de planificación previo:\n{task.context['planning_analysis']}\n"

            if 'technologies' in task.context:
                context += f"\n\nTecnologías a investigar: {', '.join(task.context['technologies'])}\n"

            if 'git_diff' in task.context:
                git_diff = task.context['git_diff']
                if git_diff.files_changed:
                    context += f"\n\nArchivos del proyecto: {', '.join(git_diff.files_changed)}\n"

        user_prompt = f"""Tarea de investigación: {task.description}
{context}

Por favor, proporciona un informe de investigación que incluya:

1. **ANÁLISIS DE REQUISITOS**
   - ¿Qué se necesita lograr técnicamente?
   - ¿Cuáles son los criterios de éxito?

2. **OPCIONES DISPONIBLES**
   Para cada opción/librería/framework:
   - Nombre y descripción
   - Ventajas (✅)
   - Desventajas (⚠️)
   - Casos de uso ideales

3. **RECOMENDACIÓN**
   - ¿Cuál es la mejor opción?
   - ¿Por qué? (justificación técnica)
   - ¿Qué consideraciones especiales hay?

4. **MEJORES PRÁCTICAS**
   - Patrones recomendados
   - Consideraciones de seguridad
   - Consideraciones de performance

Sé específico y proporciona ejemplos cuando sea relevante."""

        self.print_thinking("Analizando requisitos técnicos...")
        self.print_action("Buscando documentación...")
        self.print_action("Comparando opciones...")

        response = self.call_claude(user_prompt)

        print(f"\n📊 RESULTADOS DE LA INVESTIGACIÓN:\n")
        print(response)
        print()

        self.print_result("Investigación completada")

        return response
