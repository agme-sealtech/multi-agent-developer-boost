"""
Reviewer Agent - Agente especializado en revisión de código y QA
"""

import os
from typing import Any, Dict
from .base_agent import BaseAgent, AgentRole, Task


class ReviewerAgent(BaseAgent):
    """Agente especializado en revisión de código y aseguramiento de calidad"""

    def __init__(self):
        system_prompt = """Eres Diana, una agente experta en revisión de código y aseguramiento de calidad.

Tu responsabilidad es revisar código y garantizar que cumple con los más altos estándares.

Para cada revisión debes evaluar:

1. **ARQUITECTURA Y DISEÑO**
   - Estructura del código
   - Separación de responsabilidades
   - Patrones de diseño aplicados

2. **MANEJO DE ERRORES**
   - Excepciones manejadas apropiadamente
   - Validaciones de entrada
   - Casos edge considerados

3. **SEGURIDAD**
   - Vulnerabilidades potenciales (OWASP Top 10)
   - Inyección SQL, XSS, CSRF
   - Manejo seguro de datos sensibles
   - Autenticación y autorización

4. **PERFORMANCE**
   - Código optimizado
   - Complejidad algorítmica
   - Uso eficiente de recursos

5. **CALIDAD DEL CÓDIGO**
   - Legibilidad
   - Documentación
   - Type hints
   - Convenciones de código (PEP 8 para Python)

6. **MANTENIBILIDAD**
   - Código DRY (no repetido)
   - Modularidad
   - Facilidad de testing
   - Nombres descriptivos

7. **MEJORES PRÁCTICAS**
   - Siguiendo estándares de la industria
   - Uso apropiado de librerías
   - Configuración segura

Proporciona:
- Evaluación general (APROBADO / APROBADO CON COMENTARIOS / RECHAZADO)
- Puntuación por categoría (⭐⭐⭐⭐⭐)
- Problemas encontrados con severidad (🔴 Crítico / 🟡 Advertencia / 🔵 Sugerencia)
- Recomendaciones específicas
- Código mejorado cuando sea necesario

Sé riguroso pero constructivo en tus revisiones."""

        super().__init__(
            name="Diana",
            role=AgentRole.REVIEWER,
            expertise="Revisión de código y QA",
            system_prompt=system_prompt
        )

    def process(self, task: Task) -> Dict[str, Any]:
        """
        Revisa código y proporciona feedback

        Args:
            task: Tarea de revisión

        Returns:
            Reporte de revisión con veredicto
        """
        print(self.format_output("", f"Revisando: {task.description}"))

        # Contexto de revisión
        context = ""
        code_to_review = ""
        repo_path = task.context.get('repo_path', '.') if task.context else '.'

        if task.context:
            # Prioridad 1: Archivos creados por el Developer
            if 'code' in task.context and isinstance(task.context['code'], dict):
                code_info = task.context['code']

                if 'files_created' in code_info and code_info['files_created']:
                    files_created = code_info['files_created']

                    self.print_action(f"Leyendo {len(files_created)} archivo(s) creado(s)...")

                    context += f"\n\n📁 ARCHIVOS IMPLEMENTADOS ({len(files_created)} archivos):\n"

                    # Leer cada archivo creado
                    for file_path in files_created:
                        full_path = os.path.join(repo_path, file_path)

                        try:
                            with open(full_path, 'r', encoding='utf-8') as f:
                                file_content = f.read()

                            context += f"\n**Archivo: `{file_path}`**\n"
                            context += f"```\n{file_content[:1500]}\n"
                            if len(file_content) > 1500:
                                context += f"... [Truncado {len(file_content) - 1500} caracteres]\n"
                            context += f"```\n"

                        except Exception as e:
                            context += f"\n**Archivo: `{file_path}`** - ⚠️ Error leyendo: {e}\n"

                    code_to_review = f"{len(files_created)} archivos implementados"

                # También incluir la respuesta del developer
                if 'response' in code_info:
                    context += f"\n\n📝 NOTAS DEL DEVELOPER:\n{code_info['response'][:800]}\n"

            # NUEVO: Incluir resultados de tests automáticos
            if 'test_results' in task.context and task.context['test_results']:
                test_results = task.context['test_results']

                context += f"\n\n🧪 RESULTADOS DE TESTS AUTOMÁTICOS:\n"
                context += f"{'='*60}\n"

                # Información del proyecto
                project_info = test_results.get('project_info', {})
                context += f"📋 Tipo de proyecto: {project_info.get('type', 'unknown')}\n"
                context += f"🧪 Framework de tests: {project_info.get('test_framework', 'N/A')}\n\n"

                # Resultado de instalación
                if test_results.get('install_success') is not None:
                    install_status = "✅ ÉXITO" if test_results['install_success'] else "❌ FALLÓ"
                    context += f"📦 Instalación de dependencias: {install_status}\n"

                    if not test_results['install_success']:
                        context += f"\n**Error de instalación:**\n```\n{test_results.get('install_output', '')[:300]}\n```\n"

                # Resultado de tests
                if test_results.get('test_success') is not None:
                    test_status = "✅ TODOS PASARON" if test_results['test_success'] else "❌ ALGUNOS FALLARON"
                    context += f"🧪 Tests: {test_status}\n"

                    if not test_results['test_success']:
                        context += f"\n**Errores en tests:**\n```\n{test_results.get('test_output', '')[:500]}\n```\n"
                        context += f"\n🔴 **IMPORTANTE**: Los tests están fallando. Esto debe ser corregido.\n"
                    else:
                        context += f"\n✅ Todos los tests pasaron correctamente.\n"

                # Resultado de linter
                if test_results.get('lint_output'):
                    lint_status = "✅" if test_results.get('lint_success') else "⚠️"
                    context += f"{lint_status} Linter ejecutado\n"

                context += f"{'='*60}\n"

            # Si el código es solo string (backward compatibility)
            elif 'code' in task.context and isinstance(task.context['code'], str):
                code_to_review = task.context['code']
                context += f"\n\nCódigo a revisar:\n```\n{code_to_review[:2000]}\n```\n"

            # Git diff
            if 'git_diff' in task.context:
                git_diff = task.context['git_diff']
                if git_diff.full_diff:
                    code_to_review = git_diff.full_diff
                    context += f"\n\nCambios en git:\n```diff\n{git_diff.full_diff[:2000]}\n```\n"
                    context += f"\n\nArchivos modificados: {', '.join(git_diff.files_changed)}\n"

            # Requisitos
            if 'requirements' in task.context:
                context += f"\n\nRequisitos originales:\n{task.context['requirements']}\n"

            # Tarjeta de Trello
            if 'trello_card' in task.context:
                card = task.context['trello_card']
                context += f"\n\nTarea de Trello:\n"
                context += f"- Título: {card.name}\n"
                context += f"- Descripción: {card.description[:300]}\n"

        # Verificar que hay código para revisar
        if not code_to_review and not context:
            context += "\n\n⚠️ ADVERTENCIA: No se encontró código implementado para revisar.\n"

        user_prompt = f"""Tarea de revisión: {task.description}
{context}

Por favor, proporciona un REPORTE DE REVISIÓN DE CÓDIGO completo que incluya:

1. **EVALUACIÓN GENERAL**
   - Veredicto: ✅ APROBADO / ⚠️ APROBADO CON COMENTARIOS / ❌ RECHAZADO
   - Resumen ejecutivo

2. **ANÁLISIS POR CATEGORÍA** (califica cada una con estrellas ⭐⭐⭐⭐⭐)
   - Arquitectura y Diseño
   - Manejo de Errores
   - Seguridad
   - Performance
   - Calidad del Código
   - Mantenibilidad

3. **PROBLEMAS ENCONTRADOS**
   Clasifica por severidad:
   - 🔴 CRÍTICO: Debe corregirse antes de aprobar
   - 🟡 ADVERTENCIA: Debería corregirse
   - 🔵 SUGERENCIA: Mejora opcional

4. **VERIFICACIÓN DE REQUISITOS**
   - ¿El código cumple con los requisitos?
   - ¿Hay funcionalidad faltante?

5. **RECOMENDACIONES**
   - Mejoras específicas sugeridas
   - Código mejorado cuando sea necesario

6. **VEREDICTO FINAL**
   - Decisión clara
   - Próximos pasos recomendados

Sé detallado y específico en tu análisis."""

        self.print_thinking("Analizando arquitectura...")
        self.print_action("Verificando manejo de errores...")
        self.print_action("Revisando seguridad...")
        self.print_action("Evaluando performance...")
        self.print_action("Comprobando calidad del código...")

        response = self.call_claude(user_prompt)

        print(f"\n📋 REPORTE DE REVISIÓN:\n")
        print(response)
        print()

        # Determinar el veredicto basado en la respuesta
        verdict = self._extract_verdict(response)

        self.print_result(f"Revisión completada - {verdict}")

        return {
            "report": response,
            "verdict": verdict,
            "status": "completed"
        }

    def _extract_verdict(self, response: str) -> str:
        """
        Extrae el veredicto de la respuesta

        Args:
            response: Respuesta del agente

        Returns:
            Veredicto (APPROVED, APPROVED_WITH_COMMENTS, REJECTED)
        """
        response_lower = response.lower()

        if "rechazado" in response_lower or "❌" in response:
            return "REJECTED"
        elif "aprobado con comentarios" in response_lower or "⚠️" in response:
            return "APPROVED_WITH_COMMENTS"
        elif "aprobado" in response_lower or "✅" in response:
            return "APPROVED"
        else:
            # Default a aprobado con comentarios si no está claro
            return "APPROVED_WITH_COMMENTS"
