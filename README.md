# 🤖 LangChain Text2SQL Agent (MCP Server)

Un agente inteligente construido con **LangChain** y **FastMCP** que convierte preguntas en lenguaje natural a consultas SQL, exponiendo sus capacidades como herramientas MCP (Model Context Protocol). Utiliza GPT-4o como modelo de lenguaje y SQLite como base de datos de ejemplo con datos de clientes.

## ✨ Funcionalidades

- **`listar_clientes`** — Obtiene todos los registros de la tabla de clientes directamente.
- **`consultar_negocio`** — Responde preguntas complejas en lenguaje natural usando Text2SQL (ej: *"¿Cuántos clientes recurrentes tenemos?"*).

## 🗂️ Estructura del proyecto

```
langchain-text2sql-agent/
├── main.py            # Servidor MCP con el agente LangChain
├── clientes.db        # Base de datos SQLite de ejemplo
├── pyproject.toml     # Dependencias del proyecto (uv)
├── uv.lock            # Lockfile de uv
├── .gitignore
├── Dockerfile
└── README.md
```

---

## 🚀 Instalación y ejecución local

### Requisitos previos

- Python 3.10 o superior
- [`uv`](https://docs.astral.sh/uv/) (gestor de paquetes recomendado)
- Una API Key de OpenAI

### 1. Clonar el repositorio

```bash
git clone https://github.com/johanpina/langchain-text2sql-agent.git
cd langchain-text2sql-agent
```

### 2. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto con tu API Key de OpenAI:

```bash
cp .env.example .env  # si existe, o crea el archivo manualmente
```

Contenido del `.env`:

```env
OPENAI_API_KEY=sk-...tu-api-key-aqui...
```

### 3. Instalar dependencias

Con `uv` (recomendado):

```bash
uv sync
```

Con `pip` estándar:

```bash
pip install -r requirements.txt
# o instalando directamente desde pyproject.toml
pip install .
```

### 4. Ejecutar el servidor MCP

```bash
uv run python main.py
```

El servidor quedará corriendo en `http://localhost:8090`.

---

## 🐳 Despliegue con Docker

### Opción A — Usando Docker directamente

**1. Construir la imagen:**

```bash
docker build -t langchain-text2sql-agent .
```

**2. Ejecutar el contenedor:**

```bash
docker run -d \
  --name text2sql-agent \
  -p 8090:8090 \
  -e OPENAI_API_KEY=sk-...tu-api-key... \
  langchain-text2sql-agent
```

**3. Verificar que está corriendo:**

```bash
docker logs text2sql-agent
```

### Opción B — Con variable de entorno desde archivo `.env`

```bash
docker run -d \
  --name text2sql-agent \
  -p 8090:8090 \
  --env-file .env \
  langchain-text2sql-agent
```

### Detener y eliminar el contenedor

```bash
docker stop text2sql-agent
docker rm text2sql-agent
```

---

## 🧪 Ejemplos de uso

Una vez que el servidor está corriendo, puedes interactuar con las herramientas MCP desde cualquier cliente compatible (Claude Desktop, etc.).

**Ejemplos de preguntas para `consultar_negocio`:**

- `¿Cuántos clientes tenemos en total?`
- `¿Cuál es el sector con más clientes?`
- `¿Qué clientes pertenecen al sector tecnología?`
- `¿Cuántos clientes tienen email registrado?`

---

## ⚙️ Configuración del servidor MCP en Claude Desktop

Agrega esto a tu archivo de configuración de Claude Desktop (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "agente-clientes": {
      "command": "uv",
      "args": ["run", "python", "main.py"],
      "cwd": "/ruta/al/proyecto",
      "env": {
        "OPENAI_API_KEY": "sk-...tu-api-key..."
      }
    }
  }
}
```

---

## 🛠️ Stack tecnológico

| Componente | Tecnología |
|---|---|
| Modelo LLM | GPT-4o (OpenAI) |
| Framework agente | LangChain + LangChain Community |
| Servidor MCP | FastMCP |
| Base de datos | SQLite (via SQLAlchemy) |
| Gestor de paquetes | uv |

---

## 📄 Licencia

MIT
