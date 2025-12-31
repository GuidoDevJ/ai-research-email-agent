from pydantic import BaseModel, Field


class WebSearchItem(BaseModel):
    reason: str = Field(
        description="Tu razonamiento de por qué esta búsqueda es importante para la consulta."
    )

    query: str = Field(
        description="El término de búsqueda para usar para la búsqueda web."
    )


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(
        description="Una lista de búsquedas web a realizar para responder la consulta."
    )
