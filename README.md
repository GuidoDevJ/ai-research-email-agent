# Email Sender - Sistema de Agentes con OpenAI

Sistema de agentes inteligentes construido con el OpenAI Agents SDK para automatizar investigación, redacción y envío de emails. Incluye interfaz web interactiva con Gradio.

## 🚀 Características

- **Interfaz Web Gradio**: Interfaz gráfica moderna y fácil de usar
- **Sistema de Agentes Multi-Nivel**: Orquestación automática de tareas complejas
- **BaseAgent**: Clase base simplificada con soporte async, Pydantic y structured outputs
- **PlannerAgent**: Genera planes y términos de búsqueda
- **SearchAgent**: Busca información en la web con WebSearchTool
- **WriterAgent**: Redacta informes y documentos en markdown
- **EmailAgent**: Crea y envía emails HTML con SendGrid
- **MainAgent**: Coordinador que orquesta el flujo completo de investigación
- **Pydantic**: Validación de datos y structured outputs
- **Async/Await**: Ejecución asíncrona nativa
- **Logging**: Trazabilidad completa de operaciones en tiempo real

## 📦 Instalación

```bash
# Clonar el repositorio
git clone <url>
cd email-sender

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus API keys
```

## ⚙️ Configuración

Edita el archivo `.env` con tus credenciales:

```env
OPENAI_API_KEY=sk-tu-api-key-aqui
SENDGRID_API_KEY=SG.tu-sendgrid-api-key-aqui
```

### Obtener API Keys

- **OpenAI**: [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- **SendGrid**: [sendgrid.com/free](https://sendgrid.com/free) (plan gratuito disponible)

## 🎯 Uso Básico

### Interfaz Web (Recomendado)

Ejecuta la aplicación con interfaz Gradio:

```bash
python src/app.py
```

Esto abrirá una interfaz web en tu navegador donde podrás:
1. Ingresar tu consulta de investigación
2. Especificar el email del destinatario
3. Ver el proceso en tiempo real
4. Recibir automáticamente el informe por email

### CLI (Línea de comandos)

Ejecuta el flujo completo desde la terminal:

```bash
python src/main.py
```

### Ejemplo Programático

```python
import asyncio
from dotenv import load_dotenv
from agents_v1.main_agent import EmailSenderAgent

load_dotenv()

async def main():
    email_sender = EmailSenderAgent()

    # El agente orquesta automáticamente:
    # 1. Planificación de búsqueda
    # 2. Investigación web
    # 3. Redacción de informe
    # 4. Envío por email
    result = await email_sender.run(
        "Investiga las últimas tendencias en IA generativa"
    )
    print(result)

asyncio.run(main())
```

## 📚 Flujo de Trabajo del Sistema

El sistema funciona mediante una orquestación automática de agentes:

```
Usuario → MainAgent (Coordinador)
            ↓
         PlannerAgent (Genera términos de búsqueda)
            ↓
         SearchAgent (Investiga en la web)
            ↓
         WriterAgent (Redacta informe en markdown)
            ↓
         EmailAgent (Envía por correo con SendGrid)
            ↓
         Resultado final al usuario
```

Cada agente se especializa en una tarea y el MainAgent coordina el flujo completo automáticamente.

## 🏗️ Estructura del Proyecto

```
email-sender/
├── src/
│   ├── agents_v1/              # Sistema de agentes
│   │   ├── __init__.py         # Exports del módulo
│   │   ├── base_agent.py       # Clase base con async/Pydantic
│   │   ├── main_agent.py       # Agente coordinador principal
│   │   ├── planner_agent.py    # Agente planificador
│   │   ├── search_agent.py     # Agente de búsqueda web
│   │   ├── writer_agent.py     # Agente escritor de informes
│   │   └── email_agent.py      # Agente de envío de emails
│   ├── models/                 # Modelos Pydantic
│   │   ├── reports_types.py    # Tipos para informes
│   │   └── web_seatch_types.py # Tipos para búsquedas
│   ├── tools/                  # Herramientas externas
│   │   └── send_email.py       # Tool de SendGrid
│   ├── app.py                  # Interfaz web Gradio
│   └── main.py                 # CLI para ejecución directa
├── venv/                       # Entorno virtual Python
├── .env                        # Variables de entorno (no versionado)
├── .env.example                # Template de configuración
├── .gitignore                  # Archivos ignorados por git
├── requirements.txt            # Dependencias del proyecto
└── README.md                   # Este archivo
```

## 🔧 API Reference

### MainAgent (Coordinador)

El agente principal que orquesta todo el flujo:

```python
from agents_v1.main_agent import EmailSenderAgent

email_sender = EmailSenderAgent()
result = await email_sender.run("Tu consulta de investigación")
```

**Proceso automático:**
1. Delega a PlannerAgent para generar términos de búsqueda
2. Delega a SearchAgent para investigar
3. Delega a WriterAgent para redactar
4. Delega a EmailAgent para enviar

### BaseAgent

Clase base para todos los agentes:

```python
class BaseAgent:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        model: str = "gpt-4o-mini",
        tools: Optional[List] = None,
        handoffs: Optional[List] = None
    )

    async def run(self, user_message: str) -> str:
        """Ejecuta el agente de forma asíncrona"""

    async def run_structured(
        self,
        user_message: str,
        response_model: Type[BaseModel]
    ) -> BaseModel:
        """Retorna respuesta estructurada con Pydantic"""
```

### Agentes Especializados

#### PlannerAgent
Genera planes y términos de búsqueda optimizados.

#### SearchAgent
Realiza búsquedas web y recopila información usando la WebSearchTool de OpenAI.

#### WriterAgent
Redacta informes profesionales en formato markdown.

#### EmailAgent
Formatea y envía emails HTML usando SendGrid.

## 🛠️ Crear Tu Propio Agente

```python
from agents_v1.base_agent import BaseAgent

class MiAgente(BaseAgent):
    def __init__(self, tools=None, handoffs=None):
        system_prompt = """
        Eres un agente especializado en [tu especialidad].
        Tu tarea es [descripción de la tarea].
        """

        super().__init__(
            name="MiAgente",
            system_prompt=system_prompt,
            model="gpt-4o-mini",  # o "gpt-4o"
            tools=tools,
            handoffs=handoffs
        )

# Usar el agente
import asyncio

async def main():
    agent = MiAgente()
    result = await agent.run("Tu consulta aquí")
    print(result)

asyncio.run(main())
```

## 🔍 Troubleshooting

### Error: "OPENAI_API_KEY no está configurada"
- Verifica que el archivo `.env` existe en la raíz del proyecto
- Asegúrate de que la API key es válida
- Formato correcto: `OPENAI_API_KEY=sk-...`

### Error: "SENDGRID_API_KEY no está configurada"
- Configura tu API key de SendGrid en `.env`
- Formato: `SENDGRID_API_KEY=SG...`
- Verifica tu email en SendGrid: Settings → Sender Authentication

### La interfaz Gradio no se abre
- Verifica que Gradio está instalado: `pip install gradio>=4.0.0`
- Intenta especificar un puerto: modifica `app.py` y usa `demo.launch(server_port=7860)`

### Emails no se envían
- Verifica que tu email de remitente esté verificado en SendGrid
- Revisa los logs en la consola para ver el error específico
- Confirma que tienes créditos en SendGrid (plan gratuito: 100 emails/día)

### ImportError o ModuleNotFoundError
- Asegúrate de estar en el entorno virtual: `source venv/bin/activate` (Linux/Mac) o `venv\Scripts\activate` (Windows)
- Reinstala dependencias: `pip install -r requirements.txt`

## 🎓 Recursos de Aprendizaje

### Documentación Oficial
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - SDK oficial de agentes
- [OpenAI Platform](https://platform.openai.com/docs) - Documentación de API
- [Pydantic Documentation](https://docs.pydantic.dev/) - Validación de datos
- [SendGrid API Docs](https://docs.sendgrid.com/) - Envío de emails
- [Gradio Documentation](https://www.gradio.app/docs) - Interfaces web

### Conceptos Clave
- **Agentes**: Unidades autónomas con tareas específicas
- **Handoffs**: Delegación de tareas entre agentes
- **Tools**: Funciones que los agentes pueden ejecutar
- **Structured Outputs**: Respuestas validadas con Pydantic
- **Async/Await**: Programación asíncrona en Python

## 🚀 Próximos Pasos y Mejoras

Posibles extensiones del proyecto:

- [ ] Agregar soporte para múltiples idiomas
- [ ] Implementar caché de búsquedas para reducir costos
- [ ] Agregar más formatos de salida (PDF, HTML, etc.)
- [ ] Integrar base de datos para historial de consultas
- [ ] Agregar autenticación de usuarios en Gradio
- [ ] Implementar rate limiting y quotas
- [ ] Añadir tests unitarios y de integración

## 🤝 Contribuir

Las contribuciones son bienvenidas:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agrega nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## ✨ Tecnologías Utilizadas

Este proyecto fue construido con:

- **[OpenAI Agents Python SDK](https://github.com/openai/openai-agents-python)** - Framework de agentes inteligentes
- **[OpenAI API](https://platform.openai.com/)** - Modelos GPT-4o y GPT-4o-mini
- **[Pydantic](https://docs.pydantic.dev/)** - Validación de datos y structured outputs
- **[SendGrid](https://sendgrid.com/)** - Servicio de envío de emails
- **[Gradio](https://www.gradio.app/)** - Interfaz web interactiva
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)** - Gestión de variables de entorno

## 📊 Requisitos del Sistema

- **Python**: 3.12 o superior
- **Sistema Operativo**: Windows, macOS, Linux
- **Memoria RAM**: Mínimo 4GB recomendado
- **Conexión a Internet**: Requerida para API calls

## ⚡ Rendimiento

- Tiempo promedio de procesamiento: 30-60 segundos (depende de la complejidad)
- Costo aproximado por consulta: $0.01 - $0.05 USD (usando gpt-4o-mini)
- Límite de emails SendGrid (plan gratuito): 100/día

---

