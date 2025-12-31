from agents import WebSearchTool

from .base_agent import BaseAgent


class SearchAgent(BaseAgent):
    """
    Agente especializado en buscar información.
    Puede recibir tools como WebSearchTool.
    """

    def __init__(self, tools=None):
        INSTRUCTIONS = "Eres un asistente de investigación. Dado un término de búsqueda, buscas en la web ese término y \
        producí una descripción concisa de los resultados. La descripción debe tener 2-3 párrafos y menos de 300 \
        palabras. Captura los puntos principales. Escribe de manera concisa, no es necesario tener frases completas o buena \
        gramática. Esto será consumido por alguien que está sintetizando un informe, por lo que es vital que captures el \
        esencia y ignores cualquier fluff. No incluyas ningún comentario adicional más que la descripción en sí."

        super().__init__(
            name="Search",
            system_prompt=INSTRUCTIONS,
            tools=(
                [WebSearchTool(search_context_size="low")] if tools is None else tools
            ),
        )
