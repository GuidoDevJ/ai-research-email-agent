import asyncio
from typing import Tuple, Optional

import gradio as gr
from dotenv import load_dotenv

from agents_v1.main_agent import EmailSenderAgent

# Cargar variables de entorno
load_dotenv()


class ChatInterface:
    """Interfaz de chat para el sistema de agentes de investigación por email."""

    def __init__(self):
        self.email_sender: Optional[EmailSenderAgent] = None
        self.current_process_status: str = ""

    async def process_message(
        self, query: str, to_email: str, history: list
    ) -> Tuple[list, str]:
        """
        Procesa el mensaje del usuario y ejecuta el flujo de investigación.

        Args:
            query: La consulta de investigación del usuario
            to_email: Email del destinatario del informe
            history: Historial del chat

        Returns:
            Tuple con el historial actualizado y mensaje de estado
        """
        # Validaciones
        if not query.strip():
            return history, "⚠️ Por favor ingresa una consulta válida"

        if not to_email.strip():
            return history, "⚠️ Por favor ingresa un email de destinatario"

        # Validación básica de email
        if "@" not in to_email or "." not in to_email:
            return history, "⚠️ El email no parece válido"

        # Agregar mensaje del usuario al historial (formato Gradio 6.0)
        history.append({"role": "user", "content": query})
        history.append({"role": "assistant", "content": "🔄 Procesando..."})

        try:
            # Actualizar estado inicial
            self.current_process_status = f"""🔄 **Procesando consulta**

📝 Consulta: {query}
📧 Destinatario: {to_email}

⏳ Iniciando proceso..."""

            # Crear instancia del agente con el email del destinatario
            self.email_sender = EmailSenderAgent(to_email=to_email)

            # Actualizar estado: Paso 1
            self.current_process_status = f"""🔄 **En progreso**

✓ Agente inicializado
⏳ Paso 1/4: Generando plan de búsqueda..."""

            # Ejecutar el flujo completo (internamente hace todos los pasos)
            result = await self.email_sender.run(query)

            # Preparar respuesta exitosa
            response = f"""✅ **Proceso completado exitosamente**

📧 **Destinatario:** {to_email}

📊 **Flujo ejecutado:**
1. ✓ Plan de búsqueda generado
2. ✓ Búsquedas web realizadas
3. ✓ Informe completo creado
4. ✓ Email enviado

📬 **Resultado del envío:**
```
{result}
```

🎉 El informe detallado ha sido enviado a tu correo electrónico.
Revisa tu bandeja de entrada (y spam si no lo encuentras)."""

            # Actualizar el último mensaje del asistente con la respuesta
            history[-1] = {"role": "assistant", "content": response}

            # Estado final
            self.current_process_status = f"""✅ **Completado**

📧 Email enviado exitosamente a: {to_email}
⏱️ Proceso finalizado

Puedes hacer una nueva consulta cuando quieras."""

            return history, self.current_process_status

        except Exception as e:
            error_response = f"""❌ **Error durante el proceso**

**Detalle del error:**
```
{str(e)}
```

🔍 **Posibles causas:**
• Sin créditos en OpenAI (verifica tu cuenta)
• API key de SendGrid inválida o sin créditos
• Email de destino incorrecto
• Problemas de conexión a internet

💡 **Solución:**
1. Verifica tus API keys en el archivo .env
2. Asegúrate de tener créditos activos
3. Intenta de nuevo o contacta soporte"""

            history[-1] = {"role": "assistant", "content": error_response}

            self.current_process_status = f"""❌ **Error**

{str(e)}

Por favor revisa la configuración y vuelve a intentar."""

            return history, self.current_process_status

    def clear_chat(self):
        """Limpia el historial del chat y resetea el estado."""
        self.current_process_status = "⏳ Esperando nueva consulta..."
        return [], self.current_process_status


def create_interface():
    """Crea y configura la interfaz de Gradio con todas las mejoras."""

    chat_interface = ChatInterface()

    with gr.Blocks(title="Sistema de Investigación IA") as demo:

        gr.Markdown(
            """
        # 🔬 Sistema de Investigación Inteligente con Multi-Agentes

        **Powered by OpenAI & SendGrid**

        Este sistema utiliza un pipeline de 4 agentes especializados de IA que trabajan en conjunto:

        | Agente | Función |
        |--------|---------|
        | 📝 **Planner** | Analiza tu consulta y genera estrategia de búsqueda |
        | 🔍 **Searcher** | Realiza múltiples búsquedas web en paralelo |
        | ✍️ **Writer** | Crea un informe profesional con los hallazgos |
        | 📧 **Email** | Envía el informe formateado en HTML a tu email |

        ---
        """
        )

        with gr.Row():
            # Columna principal - Chat
            with gr.Column(scale=3):
                chatbot = gr.Chatbot(
                    label="💬 Conversación",
                    height=450,
                    show_label=True,
                    layout="bubble",  # Layout de burbujas para Gradio 6.0
                )

                with gr.Row():
                    query_input = gr.Textbox(
                        label="🔎 Tu consulta de investigación",
                        placeholder="Ej: Busca información sobre las últimas tendencias en IA generativa y sus aplicaciones en medicina",
                        lines=3,
                        scale=4,
                    )

                with gr.Row():
                    email_input = gr.Textbox(
                        label="📧 Email del destinatario",
                        placeholder="tu-email@example.com",
                        value="guidogauna9@gmail.com",
                        scale=3,
                    )

                with gr.Row():
                    submit_btn = gr.Button(
                        "🚀 Iniciar Investigación", variant="primary", scale=2
                    )
                    clear_btn = gr.Button("🗑️ Limpiar Chat", scale=1)

            # Columna lateral - Estado y ejemplos
            with gr.Column(scale=1):
                status_box = gr.Textbox(
                    label="📊 Estado del Proceso",
                    value="⏳ Esperando consulta...",
                    interactive=False,
                    lines=12,
                )

                gr.Markdown(
                    """
                ### 💡 Ejemplos de Consultas

                **Tecnología:**
                - "Investiga el impacto de GPT-4 en la educación"
                - "Busca tendencias en ciberseguridad 2024"

                **Ciencia:**
                - "Últimos avances en fusión nuclear"
                - "Descubrimientos recientes en neurociencia"

                **Negocios:**
                - "Analiza el mercado de vehículos eléctricos"
                - "Tendencias en e-commerce post-pandemia"

                **Salud:**
                - "Avances en tratamientos contra el cáncer"
                - "Innovaciones en telemedicina"
                """
                )

                gr.Markdown(
                    """
                ---
                ### ⚙️ Configuración

                - **Modelo IA:** GPT-4o-mini
                - **Búsquedas:** Paralelas (async)
                - **Formato:** HTML profesional
                - **Timeout:** 5 min por consulta
                """
                )

        # Footer con información adicional
        gr.Markdown(
            """
        ---

        ### ⚠️ Importante

        - Asegúrate de tener **créditos activos** en OpenAI y SendGrid
        - El proceso puede tomar **1-3 minutos** dependiendo de la complejidad
        - Revisa tu **carpeta de spam** si no recibes el email
        - Cada consulta consume créditos de API

        ### 🔐 Privacidad

        - Tus consultas se procesan de forma segura
        - No almacenamos historial permanente
        - Los emails se envían mediante SendGrid encriptado

        ---

        **Versión:** 1.0.0 | **Licencia:** MIT | **Soporte:** guidogauna9@gmail.com
        """
        )

        # Event handlers
        async def on_submit(query, email, history):
            """Handler para el botón de enviar."""
            return await chat_interface.process_message(query, email, history)

        # Conectar eventos
        submit_btn.click(
            fn=on_submit,
            inputs=[query_input, email_input, chatbot],
            outputs=[chatbot, status_box],
        )

        clear_btn.click(fn=chat_interface.clear_chat, outputs=[chatbot, status_box])

        # También permitir envío con Enter en el campo de consulta
        query_input.submit(
            fn=on_submit,
            inputs=[query_input, email_input, chatbot],
            outputs=[chatbot, status_box],
        )

        # Ejemplos rápidos (clic para autocompletar)
        with gr.Row():
            gr.Examples(
                examples=[
                    [
                        "Busca información sobre las últimas tendencias en inteligencia artificial generativa",
                        "guidogauna9@gmail.com",
                    ],
                    [
                        "Investiga los avances recientes en computación cuántica y sus aplicaciones",
                        "guidogauna9@gmail.com",
                    ],
                    [
                        "Analiza el impacto de ChatGPT en la educación moderna",
                        "guidogauna9@gmail.com",
                    ],
                    [
                        "Resume los últimos descubrimientos en energías renovables",
                        "guidogauna9@gmail.com",
                    ],
                ],
                inputs=[query_input, email_input],
                label="📚 Haz clic en un ejemplo para probarlo",
            )

    return demo


def main():
    """Función principal para lanzar la aplicación."""

    print("\n" + "=" * 60)
    print("Iniciando Sistema de Investigacion con IA")
    print("=" * 60)
    print("\nLa interfaz se abrira en tu navegador...")
    print("URL local: http://localhost:7860")
    print("Presiona Ctrl+C para detener el servidor\n")

    # Tema personalizado para Gradio 6.0
    custom_theme = gr.themes.Soft(primary_hue="blue", secondary_hue="slate")

    # Crear la interfaz
    demo = create_interface()

    # Lanzar con configuración optimizada (Gradio 6.0)
    demo.launch(
        theme=custom_theme,
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True,
    )


if __name__ == "__main__":
    main()
