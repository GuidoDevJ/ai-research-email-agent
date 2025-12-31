import os
from typing import Dict

import sendgrid
from agents import function_tool
from sendgrid.helpers.mail import Content, Email, Mail, To


@function_tool
def send_email(subject: str, html_body: str, to_email: str = None) -> Dict[str, str]:
    """
    Envía un correo electrónico usando SendGrid.

    Args:
        subject: Asunto del correo
        html_body: Contenido HTML del correo
        to_email: Email del destinatario (opcional, usa el default si no se proporciona)

    Returns:
        Dict con el estado del envío
    """
    try:
        # Obtener API key desde variables de entorno
        api_key = os.environ.get("SENDGRID_API_KEY")
        if not api_key:
            return {
                "status": "error",
                "message": "SENDGRID_API_KEY no está configurada en el .env",
            }

        # Configurar SendGrid
        sg = sendgrid.SendGridAPIClient(api_key=api_key)

        # Email del remitente (debe estar verificado en SendGrid)
        from_email = Email("rubentico220@gmail.com")

        # Email del destinatario
        if to_email is None:
            to_email = "alejandravalen0509@gmail.com"

        to = To(to_email)

        # Crear el contenido
        content = Content("text/html", html_body)

        # Crear el mail
        mail = Mail(from_email, to, subject, content)

        # Enviar
        response = sg.client.mail.send.post(request_body=mail.get())

        # Verificar respuesta
        if response.status_code >= 200 and response.status_code < 300:
            return {
                "status": "success",
                "message": f"Email enviado exitosamente a {to_email}",
                "status_code": response.status_code,
            }
        else:
            return {
                "status": "error",
                "message": f"Error al enviar email: {response.status_code}",
                "status_code": response.status_code,
            }

    except Exception as e:
        return {"status": "error", "message": f"Excepción al enviar email: {str(e)}"}
