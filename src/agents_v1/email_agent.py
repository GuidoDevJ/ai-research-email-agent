from tools.send_email import send_email

from .base_agent import BaseAgent


class EmailAgent(BaseAgent):
    """
    Agente especializado en crear y enviar emails.
    Tiene acceso a la herramienta send_email.
    """

    def __init__(self, to_email: str = "guidogauna9@gmail.com"):
        INSTRUCTIONS = f"""Eres capaz de enviar un correo electrónico HTML bien formateado basado en un informe detallado.
        Se te proporcionará un informe detallado. Debes usar tu herramienta para enviar un correo electrónico a {to_email}, 
        proporcionando el informe convertido en HTML limpio, bien presentado con un asunto adecuado."""
        # Inicializar con la herramienta de envío de email
        super().__init__(
            name="EmailAgent", system_prompt=INSTRUCTIONS, tools=[send_email]
        )
