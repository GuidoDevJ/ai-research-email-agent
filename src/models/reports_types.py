from pydantic import BaseModel, Field


class ReportData(BaseModel):
    short_summary: str = Field(
        description="Un resumen de 2-3 párrafos de los resultados."
    )

    markdown_report: str = Field(description="El informe final")

    follow_up_questions: list[str] = Field(
        description="Temas sugeridos para investigar más"
    )
