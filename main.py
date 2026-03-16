import os
from dotenv import load_dotenv
from fastmcp import FastMCP
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from sqlalchemy import create_engine, text

# Cargar variables de entorno desde .env
load_dotenv()

# Configuración de la base de datos
DB_PATH = "clientes.db"
engine = create_engine(f"sqlite:///{DB_PATH}")
db = SQLDatabase(engine)

# Configuración del modelo y agente de LangChain
# Se asume que OPENAI_API_KEY está en el .env
llm = ChatOpenAI(model="gpt-4o", temperature=0)
agent_executor = create_sql_agent(
    llm, 
    db=db, 
    agent_type="openai-tools", 
    verbose=True,
    allow_dangerous_requests=True # Necesario para ejecutar SQL generado por el LLM
)

# Inicializar FastMCP
mcp = FastMCP("Agente Clientes")

@mcp.tool()
def listar_clientes() -> str:
    """
    Obtiene todos los registros de la tabla de clientes de manera directa.
    Retorna una lista formateada con los datos principales de los clientes.
    """
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT id, nombre_empresa, sector, email_contacto FROM clientes"))
            rows = result.fetchall()
        
        if not rows:
            return "No hay clientes registrados en la base de datos."
        
        output = "### Listado de Clientes\n"
        for row in rows:
            output += f"- **ID {row[0]}**: {row[1]} | Sector: {row[2]} | Email: {row[3]}\n"
        return output
    except Exception as e:
        return f"Error al listar clientes: {str(e)}"

@mcp.tool()
def consultar_negocio(pregunta: str) -> str:
    """
    Responde preguntas complejas sobre el negocio usando lenguaje natural (Text2SQL).
    Ejemplo: '¿Cuántos clientes recurrentes tenemos?', '¿Cuál es el sector más común?'
    """
    try:
        response = agent_executor.invoke({"input": pregunta})
        return response["output"]
    except Exception as e:
        return f"Error al procesar la consulta: {str(e)}"

if __name__ == "__main__":
    # Para ejecutar como servidor MCP local
    mcp.run(transport="http", port=8090)

