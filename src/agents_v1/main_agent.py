import asyncio

from agents_v1 import EmailAgent, PlannerAgent, SearchAgent, WriterAgent
from models.reports_types import ReportData
from models.web_seatch_types import WebSearchItem, WebSearchPlan


class EmailSenderAgent:
    """Agente especializado en el envío de correos electrónicos utilizando SendGrid."""

    def __init__(self, to_email: str = "guidogauna9@gmail.com"):
        """
        Inicializa el agente de envío de emails.

        Args:
            to_email: Email del destinatario del informe final
        """
        self.to_email = to_email

    async def run(self, message):
        """Ejecuta el flujo completo para generar y enviar un informe por correo electrónico."""
        # 1. Crear el agente planificador y obtener los términos de búsqueda
        search_plan = await self._planner_agent(message)
        print(search_plan)
        # 2. Crear el agente buscador y obtener los resultados de búsqueda
        search_results = await self._searcher_handler(search_plan)
        print(search_results)
        # 3. Crear el agente escritor y generar el informe
        final_report = await self._write_report(search_results)
        print(final_report)
        # 4. Crear el agente de correo electrónico y enviar el informe
        email_result = await self.send_email(final_report)
        print(email_result)
        return email_result

    async def _planner_agent(self, message):
        """Crea y devuelve un agente planificador (PlannerAgent)."""

        planner = PlannerAgent()
        result = await planner.run_structured(message, WebSearchPlan)
        return result

    async def _searcher_handler(self, search_terms: WebSearchPlan):
        """Crea y devuelve un agente buscador (SearchAgent)."""

        task = [
            asyncio.create_task(self._search(item)) for item in search_terms.searches
        ]
        results = await asyncio.gather(*task)
        print(results)
        return results

    async def _search(self, item: WebSearchItem):
        """Realiza una búsqueda web simple y devuelve los resultados como texto."""
        # Aquí iría la lógica para realizar la búsqueda web
        search_agent = SearchAgent()
        query_input = f"Término de búsqueda: {item.query}\nRazón para buscar: {item.reason}"
        result = await search_agent.run(query_input)
        return result

    async def _write_report(self, search_results: list[str]):
        """Genera un informe basado en los resultados de búsqueda proporcionados."""
        # Aquí iría la lógica para generar el informe
        report = "Informe basado en los resultados de búsqueda:\n\n"
        for idx, result in enumerate(search_results, 1):
            report += f"Resultado {idx}:\n{result}\n\n"

        report_agent = WriterAgent()
        final_report = await report_agent.run_structured(report, ReportData)
        return final_report

    async def send_email(self, final_report: ReportData):
        """Envía el informe generado por correo electrónico."""
        # Pasar el to_email configurado en el constructor al EmailAgent
        email_agent = EmailAgent(to_email=self.to_email)
        result = await email_agent.run(final_report.markdown_report)
        return result
