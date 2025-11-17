"""
Base Agent - Clase base para todos los agentes del sistema multiagente
"""

import os
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from enum import Enum
import anthropic


class AgentRole(Enum):
    """Roles de los agentes"""
    ORCHESTRATOR = "orchestrator"
    PLANNER = "planner"
    RESEARCHER = "researcher"
    DEVELOPER = "developer"
    REVIEWER = "reviewer"


@dataclass
class Message:
    """Mensaje entre agentes"""
    sender: str
    receiver: str
    content: str
    metadata: Dict[str, Any] = None


@dataclass
class Task:
    """Tarea a realizar"""
    id: str
    description: str
    context: Dict[str, Any] = None
    assigned_to: str = None
    status: str = "pending"
    result: Any = None


class BaseAgent:
    """Clase base para todos los agentes que usan Claude API"""

    def __init__(
        self,
        name: str,
        role: AgentRole,
        expertise: str,
        system_prompt: str = None,
        api_key: str = None,
        model: str = None
    ):
        """
        Inicializa el agente base

        Args:
            name: Nombre del agente
            role: Rol del agente
            expertise: Área de expertise
            system_prompt: Prompt del sistema para Claude
            api_key: API key de Anthropic
            model: Modelo de Claude a usar
        """
        self.name = name
        self.role = role
        self.expertise = expertise
        self.system_prompt = system_prompt or self._default_system_prompt()
        self.message_queue: List[Message] = []

        # Configuración de Claude API
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        self.model = model or os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-5-20250929')
        self.max_tokens = int(os.getenv('CLAUDE_MAX_TOKENS', '4096'))
        self.temperature = float(os.getenv('CLAUDE_TEMPERATURE', '0.7'))

        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY is required")

        self.client = anthropic.Anthropic(api_key=self.api_key)

    def _default_system_prompt(self) -> str:
        """Prompt del sistema por defecto"""
        return f"""Eres {self.name}, un agente especializado en {self.expertise}.
Tu rol es {self.role.value}.
Proporciona respuestas claras, concisas y accionables."""

    def receive_message(self, message: Message):
        """
        Recibe un mensaje de otro agente

        Args:
            message: Mensaje recibido
        """
        self.message_queue.append(message)
        print(f"📨 [{self.name}] Mensaje recibido de {message.sender}")

    def call_claude(self, user_prompt: str, conversation_history: List[Dict] = None) -> str:
        """
        Llama a la API de Claude

        Args:
            user_prompt: Prompt del usuario
            conversation_history: Historial de conversación (opcional)

        Returns:
            Respuesta de Claude
        """
        messages = conversation_history or []
        messages.append({
            "role": "user",
            "content": user_prompt
        })

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                system=self.system_prompt,
                messages=messages
            )

            return response.content[0].text

        except Exception as e:
            print(f"❌ Error llamando a Claude API: {e}")
            return f"Error: {str(e)}"

    def process(self, task: Task) -> Any:
        """
        Procesa una tarea - debe ser implementado por las subclases

        Args:
            task: Tarea a procesar

        Returns:
            Resultado del procesamiento
        """
        raise NotImplementedError("Subclasses must implement process()")

    def format_output(self, content: str, title: str = None) -> str:
        """
        Formatea la salida del agente

        Args:
            content: Contenido a formatear
            title: Título opcional

        Returns:
            Contenido formateado
        """
        separator = "─" * 80
        header = f"\n{separator}\n"

        if title:
            header += f"🤖 [{self.name} - {self.role.value.upper()}] - {title}\n"
        else:
            header += f"🤖 [{self.name} - {self.role.value.upper()}]\n"

        header += f"{separator}\n"

        return f"{header}{content}\n{separator}"

    def print_thinking(self, message: str):
        """Imprime un mensaje de "pensamiento" del agente"""
        print(f"💭 [{self.name}] {message}")

    def print_action(self, message: str):
        """Imprime una acción del agente"""
        print(f"🔧 [{self.name}] {message}")

    def print_result(self, message: str):
        """Imprime un resultado del agente"""
        print(f"✅ [{self.name}] {message}")
