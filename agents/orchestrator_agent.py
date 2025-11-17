"""
Orchestrator Agent - Agente que coordina todo el sistema multiagente
"""

import time
from typing import Dict, Any, Optional
from .base_agent import BaseAgent, AgentRole, Task
from .planner_agent import PlannerAgent
from .researcher_agent import ResearcherAgent
from .developer_agent import DeveloperAgent
from .reviewer_agent import ReviewerAgent
from utils import GitHelper


class OrchestratorAgent(BaseAgent):
    """Agente orquestador que coordina a todos los demás agentes"""

    def __init__(self, max_retries: int = 2):
        system_prompt = """Eres el Orquestador, responsable de coordinar múltiples agentes especializados.

Tu rol es gestionar el flujo de trabajo y asegurar que todos los agentes trabajen de manera cohesiva.

Responsabilidades:
- Coordinar la ejecución de tareas entre agentes
- Gestionar el flujo de información
- Tomar decisiones sobre próximos pasos
- Garantizar la calidad del resultado final
- Reintentar el proceso cuando el code review falla"""

        super().__init__(
            name="Orchestrator",
            role=AgentRole.ORCHESTRATOR,
            expertise="Coordinación multi-agente",
            system_prompt=system_prompt
        )

        # Inicializar agentes especializados
        self.agents = {
            "planner": PlannerAgent(),
            "researcher": ResearcherAgent(),
            "developer": DeveloperAgent(),
            "reviewer": ReviewerAgent()
        }

        self.task_results = {}
        self.max_retries = max_retries
        self.current_iteration = 0
        self.execution_history = []

    def coordinate(self, project_task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Coordina la ejecución de una tarea compleja entre múltiples agentes
        con flujo completo y lógica de retry

        Args:
            project_task: Descripción de la tarea del proyecto
            context: Contexto adicional (Trello card, git diff, etc.)

        Returns:
            Resultados de todos los agentes
        """
        print(f"\n{'='*80}")
        print(f"🎼 ORCHESTRATOR - Coordinación Multi-Agente")
        print(f"{'='*80}")
        print(f"🎯 Proyecto: {project_task}")
        print(f"📊 Máximo de reintentos: {self.max_retries}")
        print(f"{'='*80}\n")

        context = context or {}

        # NUEVO: Crear branch para la tarea
        branch_created = self._create_git_branch(project_task, context)
        if branch_created:
            context['git_branch_created'] = True

        # Iniciar ciclo de ejecución con posibilidad de retry
        for iteration in range(self.max_retries + 1):
            self.current_iteration = iteration + 1

            if iteration > 0:
                print(f"\n{'#'*80}")
                print(f"🔄 REINTENTO {iteration}/{self.max_retries}")
                print(f"{'#'*80}")
                print(f"⚠️  El code review previo fue RECHAZADO. Reiniciando el flujo...")
                print(f"{'#'*80}\n")

                # Agregar feedback del review anterior al contexto
                if "review" in self.task_results:
                    context["previous_review_feedback"] = self.task_results["review"].get("report", "")

                time.sleep(2)  # Pausa breve antes de reiniciar

            # Ejecutar el flujo completo
            iteration_results = self._execute_workflow(project_task, context, iteration)

            # Guardar en historial
            self.execution_history.append({
                "iteration": iteration + 1,
                "results": iteration_results.copy(),
                "verdict": iteration_results.get("review", {}).get("verdict", "UNKNOWN")
            })

            # Verificar resultado del code review
            verdict = iteration_results.get("review", {}).get("verdict", "UNKNOWN")

            if verdict == "APPROVED" or verdict == "APPROVED_WITH_COMMENTS":
                print(f"\n{'='*80}")
                print(f"✅ FLUJO COMPLETADO EXITOSAMENTE EN ITERACIÓN {iteration + 1}")
                print(f"{'='*80}\n")

                # NUEVO: Hacer commit y push si se creó branch
                if context.get('git_branch_created'):
                    self._commit_and_push(project_task, iteration_results, context)

                self._print_final_summary(project_task, iteration_results, iteration + 1)
                return iteration_results

            elif verdict == "REJECTED":
                if iteration < self.max_retries:
                    print(f"\n{'⚠'*40}")
                    print(f"❌ Code Review RECHAZADO - Se requieren cambios")
                    print(f"🔄 Preparando reintento {iteration + 1}/{self.max_retries}...")
                    print(f"{'⚠'*40}\n")
                    time.sleep(3)  # Pausa antes del retry
                else:
                    print(f"\n{'='*80}")
                    print(f"❌ FLUJO FINALIZADO - Máximo de reintentos alcanzado")
                    print(f"{'='*80}\n")
                    self._print_final_summary(project_task, iteration_results, iteration + 1)
                    return iteration_results

        # Nunca debería llegar aquí, pero por si acaso
        return self.task_results

    def _execute_workflow(self, project_task: str, context: Dict[str, Any], iteration: int) -> Dict[str, Any]:
        """
        Ejecuta el flujo completo: Planificación -> Investigación -> Desarrollo -> Code Review

        Args:
            project_task: Descripción del proyecto
            context: Contexto de ejecución
            iteration: Número de iteración actual

        Returns:
            Resultados de la ejecución
        """
        iteration_results = {}

        # FASE 1: PLANIFICACIÓN
        print(f"\n{'='*80}")
        print(f"📋 FASE 1: PLANIFICACIÓN")
        print(f"{'='*80}\n")

        plan_task = Task(
            id=f"plan_iter_{iteration}",
            description=project_task,
            context=context
        )

        plan_result = self.agents["planner"].process(plan_task)
        iteration_results["planning"] = plan_result
        self.task_results["planning"] = plan_result

        # Actualizar Trello después de planificación
        self._update_trello_phase(context, "🎯 Planificación Completada",
                                   f"Subtareas identificadas: {len(plan_result.get('plan', []))}\n\nIteración: {iteration + 1}",
                                   "TRELLO_LIST_PLANNING")

        # FASE 2: INVESTIGACIÓN
        print(f"\n{'='*80}")
        print(f"🔬 FASE 2: INVESTIGACIÓN")
        print(f"{'='*80}\n")

        research_desc = "Investigar requisitos técnicos, librerías, frameworks y mejores prácticas para implementar la solución"

        # Si es un retry, enfocarse en los problemas encontrados
        if iteration > 0 and "previous_review_feedback" in context:
            research_desc += "\n\nPRIORIDAD: Investigar soluciones para los problemas encontrados en el code review anterior."

        research_task = Task(
            id=f"research_iter_{iteration}",
            description=research_desc,
            context={
                **context,
                "planning_analysis": plan_result.get("analysis", "")
            }
        )

        research_result = self.agents["researcher"].process(research_task)
        iteration_results["research"] = research_result
        self.task_results["research"] = research_result

        # Actualizar Trello después de investigación
        self._update_trello_phase(context, "🔬 Investigación Completada",
                                   f"Investigación técnica finalizada\n\nIteración: {iteration + 1}",
                                   "TRELLO_LIST_RESEARCH")

        # FASE 3: DESARROLLO
        print(f"\n{'='*80}")
        print(f"💻 FASE 3: DESARROLLO")
        print(f"{'='*80}\n")

        dev_desc = "Implementar la solución completa siguiendo las mejores prácticas investigadas"

        # Si es un retry, enfocarse en corregir los problemas
        if iteration > 0 and "previous_review_feedback" in context:
            dev_desc += "\n\nIMPORTANTE: Corregir los problemas identificados en el code review anterior."

        dev_task = Task(
            id=f"development_iter_{iteration}",
            description=dev_desc,
            context={
                **context,
                "research_findings": research_result,
                "requirements": project_task,
                "planning_analysis": plan_result.get("analysis", "")
            }
        )

        dev_result = self.agents["developer"].process(dev_task)
        iteration_results["development"] = dev_result
        self.task_results["development"] = dev_result

        # Actualizar Trello después de desarrollo
        files_info = ""
        if isinstance(dev_result, dict) and 'files_created' in dev_result:
            files_count = len(dev_result['files_created'])
            files_list = dev_result['files_created']
            files_info = f"**Archivos generados:** {files_count}\n"
            for f in files_list[:5]:  # Mostrar max 5
                files_info += f"- `{f}`\n"
            if files_count > 5:
                files_info += f"- ... y {files_count - 5} más\n"

        self._update_trello_phase(context, "💻 Desarrollo Completado",
                                   f"{files_info}\nIteración: {iteration + 1}",
                                   "TRELLO_LIST_DEVELOPMENT")

        # FASE 4: REVISIÓN DE CÓDIGO
        print(f"\n{'='*80}")
        print(f"🔍 FASE 4: REVISIÓN DE CÓDIGO")
        print(f"{'='*80}\n")

        review_desc = "Revisar exhaustivamente el código: arquitectura, seguridad, performance, calidad y mejores prácticas"

        review_task = Task(
            id=f"review_iter_{iteration}",
            description=review_desc,
            context={
                **context,
                "code": dev_result,
                "requirements": project_task,
                "research_findings": research_result,
                "test_results": dev_result.get("test_results") if isinstance(dev_result, dict) else None
            }
        )

        review_result = self.agents["reviewer"].process(review_task)
        iteration_results["review"] = review_result
        self.task_results["review"] = review_result

        # Actualizar Trello después de code review
        verdict = review_result.get("verdict", "UNKNOWN")
        verdict_emoji = {
            "APPROVED": "✅",
            "APPROVED_WITH_COMMENTS": "⚠️",
            "REJECTED": "❌"
        }.get(verdict, "❓")

        review_summary = f"**Veredicto:** {verdict_emoji} {verdict}\n\nIteración: {iteration + 1}"

        self._update_trello_phase(context, "🔍 Code Review Completado",
                                   review_summary,
                                   "TRELLO_LIST_REVIEW")

        return iteration_results

    def _update_trello_phase(self, context: Dict[str, Any], phase_name: str, comment: str, list_env_var: str):
        """
        Actualiza Trello con información de una fase

        Args:
            context: Contexto con información de Trello
            phase_name: Nombre de la fase
            comment: Comentario a agregar
            list_env_var: Variable de entorno con el nombre de la lista
        """
        if not context.get('trello_card'):
            return  # No hay tarjeta de Trello

        try:
            import os
            from utils import TrelloClient

            # Solo actualizar si hay credenciales de Trello
            if not os.getenv('TRELLO_API_KEY') or not os.getenv('TRELLO_API_TOKEN'):
                return

            trello_client = TrelloClient()
            trello_card = context['trello_card']

            # Obtener nombre de lista (puede ser None si no está configurado)
            list_name = os.getenv(list_env_var)

            # Actualizar fase (mueve solo si hay lista configurada)
            trello_client.update_phase(
                card_id=trello_card.id,
                phase_name=phase_name,
                comment=comment,
                list_name=list_name
            )

            print(f"   📝 Trello actualizado: {phase_name}")

        except Exception as e:
            # No fallar si Trello falla, solo log
            print(f"   ⚠️  No se pudo actualizar Trello: {e}")

    def _print_final_summary(self, project_task: str, final_results: Dict, total_iterations: int):
        """
        Imprime un resumen final detallado de la ejecución

        Args:
            project_task: Descripción del proyecto
            final_results: Resultados finales
            total_iterations: Número total de iteraciones ejecutadas
        """
        print(f"\n{'='*80}")
        print(f"✨ RESUMEN FINAL DE EJECUCIÓN")
        print(f"{'='*80}\n")

        print(f"🎯 Proyecto: {project_task}\n")

        # Mostrar historial de iteraciones si hay más de una
        if len(self.execution_history) > 1:
            print(f"📊 Historial de Iteraciones:")
            for i, entry in enumerate(self.execution_history, 1):
                verdict = entry["verdict"]
                verdict_emoji = {
                    "APPROVED": "✅",
                    "APPROVED_WITH_COMMENTS": "⚠️",
                    "REJECTED": "❌"
                }.get(verdict, "❓")

                print(f"   Iteración {i}: {verdict_emoji} {verdict}")
            print()

        print(f"📊 Ejecución Final (Iteración {total_iterations}):")
        print(f"   ✅ Planificación: Completada")
        print(f"   ✅ Investigación: Completada")
        print(f"   ✅ Desarrollo: Código generado")

        verdict = final_results.get("review", {}).get("verdict", "UNKNOWN")
        verdict_emoji = {
            "APPROVED": "✅",
            "APPROVED_WITH_COMMENTS": "⚠️",
            "REJECTED": "❌"
        }.get(verdict, "❓")

        print(f"   {verdict_emoji} Revisión de Código: {verdict}")

        print(f"\n👥 Contribuciones de Agentes:")
        print(f"   🎯 {self.agents['planner'].name} (Planner): Análisis y planificación estratégica")
        print(f"   🔬 {self.agents['researcher'].name} (Researcher): Investigación técnica y recomendaciones")
        print(f"   💻 {self.agents['developer'].name} (Developer): Implementación de código")
        print(f"   🔍 {self.agents['reviewer'].name} (Reviewer): Revisión de calidad y seguridad")

        print(f"\n📈 Estadísticas:")
        print(f"   🔢 Total de iteraciones: {total_iterations}")
        print(f"   🔄 Reintentos realizados: {total_iterations - 1}")

        # Estado final
        print(f"\n{'='*80}")
        if verdict == "APPROVED":
            print(f"🎉 ESTADO FINAL: PROYECTO APROBADO")
            print(f"✅ El código cumple con todos los estándares de calidad")
        elif verdict == "APPROVED_WITH_COMMENTS":
            print(f"⚠️  ESTADO FINAL: PROYECTO APROBADO CON COMENTARIOS")
            print(f"✅ El código es funcional pero hay sugerencias de mejora")
        else:
            print(f"❌ ESTADO FINAL: PROYECTO REQUIERE CAMBIOS")
            print(f"⚠️  Se alcanzó el máximo de reintentos ({self.max_retries})")
            print(f"💡 Revisa el reporte de code review para los detalles")
        print(f"{'='*80}\n")

    def get_execution_summary(self) -> Dict[str, Any]:
        """
        Retorna un resumen de la ejecución para uso programático

        Returns:
            Dict con resumen de la ejecución
        """
        return {
            "total_iterations": len(self.execution_history),
            "retries": len(self.execution_history) - 1,
            "final_verdict": self.task_results.get("review", {}).get("verdict", "UNKNOWN"),
            "history": self.execution_history,
            "success": self.task_results.get("review", {}).get("verdict", "") in ["APPROVED", "APPROVED_WITH_COMMENTS"]
        }

    def _create_git_branch(self, project_task: str, context: Dict[str, Any]) -> bool:
        """
        Crea un branch de Git para la tarea

        Args:
            project_task: Descripción de la tarea
            context: Contexto con información adicional

        Returns:
            True si se creó el branch exitosamente
        """
        try:
            repo_path = context.get('repo_path', '.')
            git_helper = GitHelper(repo_path)

            # Obtener ticket ID si viene de Trello
            ticket_id = None
            if 'trello_card' in context:
                ticket_id = context['trello_card'].id

            # Generar nombre de branch
            branch_name = git_helper.generate_branch_name(project_task, ticket_id)

            print(f"\n🌿 CREANDO BRANCH DE GIT")
            print(f"{'='*80}")
            print(f"   📋 Branch: {branch_name}")

            # Crear branch
            success = git_helper.create_branch(branch_name)

            if success:
                print(f"   ✅ Branch creado exitosamente")
                context['git_branch_name'] = branch_name
                print(f"{'='*80}\n")
                return True
            else:
                print(f"   ⚠️  No se pudo crear el branch (puede que ya exista o no haya repo)")
                print(f"{'='*80}\n")
                return False

        except Exception as e:
            print(f"   ⚠️  Error creando branch: {e}")
            print(f"{'='*80}\n")
            return False

    def _commit_and_push(self, project_task: str, results: Dict[str, Any], context: Dict[str, Any]):
        """
        Hace commit y push de los cambios

        Args:
            project_task: Descripción de la tarea
            results: Resultados de la ejecución
            context: Contexto con información adicional
        """
        try:
            repo_path = context.get('repo_path', '.')
            git_helper = GitHelper(repo_path)

            print(f"\n📦 CREANDO COMMIT Y HACIENDO PUSH")
            print(f"{'='*80}")

            # Obtener archivos creados
            files_created = []
            dev_result = results.get("development", {})
            if isinstance(dev_result, dict) and 'files_created' in dev_result:
                files_created = dev_result['files_created']

            # Obtener ticket ID si viene de Trello
            ticket_id = None
            if 'trello_card' in context:
                ticket_id = context['trello_card'].id

            # Generar mensaje de commit convencional
            commit_message = git_helper.generate_conventional_commit_message(
                task_description=project_task,
                files_created=files_created,
                ticket_id=ticket_id
            )

            print(f"   📝 Mensaje de commit:")
            print(f"   {commit_message.split(chr(10))[0]}")  # Primera línea

            # Agregar archivos
            print(f"\n   📂 Agregando {len(files_created)} archivo(s) al staging...")
            if files_created:
                git_helper.add_files(files_created)
            else:
                git_helper.add_files()  # Agregar todos si no hay lista específica

            # Crear commit
            print(f"   💾 Creando commit...")
            commit_success = git_helper.commit(commit_message)

            if commit_success:
                print(f"   ✅ Commit creado exitosamente")

                # Hacer push
                branch_name = context.get('git_branch_name')
                print(f"\n   🚀 Haciendo push de la rama: {branch_name}")

                push_success = git_helper.push(branch_name, set_upstream=True)

                if push_success:
                    print(f"   ✅ Push completado exitosamente")
                    print(f"\n   🎉 Rama lista para pull request!")
                else:
                    print(f"   ⚠️  Error haciendo push (puede no haber remote configurado)")
            else:
                print(f"   ⚠️  Error creando commit")

            print(f"{'='*80}\n")

        except Exception as e:
            print(f"   ❌ Error en commit/push: {e}")
            print(f"{'='*80}\n")

    def process(self, task: Task) -> Any:
        """Implementación del método process requerido por BaseAgent"""
        return self.coordinate(task.description, task.context)
