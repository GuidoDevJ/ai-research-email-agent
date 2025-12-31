import logging
from typing import List, Optional, Type

from agents import Agent, ModelSettings, Runner, trace
from pydantic import BaseModel, Field


class AgentConfig(BaseModel):
    """Configuración validada del agente usando Pydantic."""

    name: str = Field(..., min_length=1)
    system_prompt: str = Field(..., min_length=10)
    model: str = Field(default="gpt-4o-mini")
    tools: Optional[List] = Field(default=None)
    handoffs: Optional[List] = Field(default=None)
    require_tool: bool = Field(default=False)

    class Config:
        arbitrary_types_allowed = True


class BaseAgent:
    """
    Clase base simplificada para todos los agentes.

    Características:
    - Ejecución async
    - Tools configurables
    - Handoffs a otros agentes
    - Logging
    - Pydantic support
    - Structured outputs
    """

    def __init__(
        self,
        name: str,
        system_prompt: str,
        model: str = "gpt-4o-mini",
        tools: Optional[List] = None,
        handoffs: Optional[List] = None,
        require_tool: bool = False,
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model
        self.tools = tools or []
        self.handoffs = handoffs or []
        self.require_tool = require_tool
        self.logger = logging.getLogger(f"Agent.{self.name}")
        self._create_agent()

    def _create_agent(self):
        """Crea o recrea el agente con la configuración actual."""
        # La librería agents requiere siempre un ModelSettings (no puede ser None)
        if self.require_tool and self.tools:
            model_settings = ModelSettings(tool_choice="required")
        else:
            model_settings = ModelSettings()  # Configuración por defecto

        self.agent = Agent(
            name=self.name,
            model=self.model,
            instructions=self.system_prompt,
            tools=self.tools,
            handoffs=self.handoffs,
            model_settings=model_settings,
        )

    async def run(self, user_message: str) -> str:
        """Ejecuta el agente de forma asíncrona."""
        self.logger.info(f"[{self.name}] Ejecutando...")
        try:
            with trace(self.name):
                result = await Runner.run(self.agent, user_message)
                self.logger.info(f"[{self.name}] ✓ Completado")
                return result.final_output
        except Exception as e:
            error_msg = f"Error en {self.name}: {str(e)}"
            self.logger.error(error_msg)
            return error_msg

    async def run_structured(
        self, user_message: str, response_model: Type[BaseModel]
    ) -> BaseModel:
        """
        Ejecuta el agente y retorna respuesta estructurada con Pydantic.

        Ejemplo:
            class Plan(BaseModel):
                title: str
                steps: List[str]

            plan = await agent.run_structured("Crea un plan", Plan)
        """
        self.logger.info(f"[{self.name}] Structured output")

        enhanced_message = f"""{user_message}

IMPORTANTE: Responde SOLO con JSON válido:
{response_model.model_json_schema()}"""

        result = await self.run(enhanced_message)

        try:
            return response_model.model_validate_json(result)
        except Exception as e:
            self.logger.error(f"Error parsear: {e}")
            raise ValueError(f"No se pudo parsear: {e}")

    def add_tool(self, tool):
        """Agrega una herramienta al agente dinámicamente."""
        self.tools.append(tool)
        self._create_agent()
        tool_name = getattr(tool, "__name__", str(tool))
        self.logger.info(f"[{self.name}] Tool agregada: {tool_name}")

    def add_handoff(self, agent):
        """Agrega un handoff a otro agente."""
        self.handoffs.append(agent)
        self._create_agent()
        agent_name = getattr(agent, "name", str(agent))
        self.logger.info(f"[{self.name}] Handoff a: {agent_name}")

    @classmethod
    def from_config(cls, config: AgentConfig):
        """Crea un agente desde una configuración Pydantic."""
        return cls(
            name=config.name,
            system_prompt=config.system_prompt,
            model=config.model,
            tools=config.tools,
            handoffs=config.handoffs,
            require_tool=config.require_tool,
        )

    def __repr__(self):
        return (
            f"BaseAgent(name='{self.name}', "
            f"model='{self.model}', "
            f"tools={len(self.tools)})"
        )
