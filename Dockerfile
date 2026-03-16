# ---- Build stage ----
FROM python:3.12-slim AS builder

WORKDIR /app

# Instalar uv
RUN pip install uv --no-cache-dir

# Copiar archivos de dependencias
COPY pyproject.toml uv.lock ./

# Instalar dependencias en un virtualenv
RUN uv sync --frozen --no-dev

# ---- Final stage ----
FROM python:3.12-slim

WORKDIR /app

# Copiar el virtualenv generado por uv
COPY --from=builder /app/.venv /app/.venv

# Copiar el código fuente y la base de datos de ejemplo
COPY main.py .
COPY clientes.db .

# Usar el Python del virtualenv
ENV PATH="/app/.venv/bin:$PATH"

# Puerto expuesto por el servidor MCP
EXPOSE 8090

# Variable de entorno requerida (pasar al correr el contenedor)
# -e OPENAI_API_KEY=sk-...
ENV OPENAI_API_KEY=""

# Comando de arranque
CMD ["python", "main.py"]
