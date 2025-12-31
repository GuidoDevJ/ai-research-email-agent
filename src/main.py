import asyncio

from dotenv import load_dotenv

from agents_v1.main_agent import EmailSenderAgent

# Cargar variables de entorno
load_dotenv()


async def main():
    print("\n" + "=" * 60)
    print("SISTEMA DE AGENTES CON OPENAI SDK")
    print("=" * 60)

    # Crear instancia del agente principal
    email_sender = EmailSenderAgent()

    # Ejecutar el flujo completo
    message = "Busca información sobre las últimas tendencias en inteligencia artificial generativa"
    result = await email_sender.run(message)

    print("\n" + "=" * 60)
    print("PROCESO COMPLETADO")
    print("=" * 60)
    print(f"\nResultado final: {result}")


if __name__ == "__main__":
    asyncio.run(main())
