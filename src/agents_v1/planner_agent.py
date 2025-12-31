from .base_agent import BaseAgent


class PlannerAgent(BaseAgent):
    """
    Agente especializado en planificar tareas.
    Hereda de BaseAgent y define su propio system prompt.
    """

    def __init__(self, tools=None):
        HOW_MANY_SEARCHES = 3

        INSTRUCTIONS = f"Eres un asistente de investigación útil. Dado un término de búsqueda, \
        produce un conjunto de búsquedas web para realizar para responder la consulta. \
        Salida: {HOW_MANY_SEARCHES} términos para consultar."

        # Llamar al constructor de la clase padre con soporte para tools
        super().__init__(name="Planner", system_prompt=INSTRUCTIONS, tools=tools)
