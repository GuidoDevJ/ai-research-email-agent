from .base_agent import BaseAgent


class WriterAgent(BaseAgent):
    """
    Agente especializado en redacción de textos.
    Hereda de BaseAgent y define su propio system prompt.
    """

    def __init__(self, tools=None):
        INSTRUCTIONS = (
            "Eres un investigador senior encargado de escribir un informe coherente para una consulta de investigación. "
            "Se te proporcionará la consulta original y algunas investigaciones iniciales realizadas por un asistente de investigación.\n"
            "Primero, debes elaborar un esquema para el informe que describa la estructura y "
            "flujo del informe. Luego, genera el informe y devuelve ese como tu salida final.\n"
            "La salida final debe estar en formato markdown, y debe ser larga y detallada "
            "para 5-10 páginas de contenido, al menos 1000 palabras."
        )
        super().__init__(name="Writer", system_prompt=INSTRUCTIONS, tools=tools)
