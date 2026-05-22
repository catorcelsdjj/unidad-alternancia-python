import streamlit as str
import pymysql
import pandas as pd

# Configuración de los datos de conexión (Modificar con los tuyos de Aiven)
DB_HOST = "tu-proyecto-aiven.aivencloud.com"
DB_USER = "avnadmin"
DB_PASSWORD = "tu_contraseña_aiven"
DB_NAME = "defaultdb"
DB_PORT = 12345 # Sustituir por el puerto asignado por Aiven

def conectar_base_datos():
    """Establece la conexión con la base de datos MySQL en la nube."""
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=DB_PORT,
        cursorclass=pymysql.cursors.DictCursor
    )

def consultar_datos():
    """Realiza la consulta SQL para extraer los registros de la tabla usuarios."""
    conexion = conectar_base_datos()
    try:
        with conexion.cursor() as cursor:
            # Reemplazar 'usuarios' por el nombre de tu tabla en Aiven si es diferente
            sql = "SELECT * FROM usuarios"
            cursor.execute(sql)
            resultados = cursor.fetchall()
            return resultados
    finally:
        conexion.close()

# --- INTERFAZ WEB CON STREAMLIT ---
str.set_page_config(page_title="Panel de Infraestructura Crítica", page_icon="📊", layout="wide")

str.title("📊 Monitorización de Sistemas Críticos - Base de Datos")
str.write("Análisis dinámico de accesibilidad y visualización de registros almacenados en Aiven Cloud.")

str.markdown("---")

# Botón manual para recarga de datos
if str.button("🔄 Actualizar Datos de la Red"):
    str.rerun()

try:
    # Intento de extracción de datos
    datos = consultar_datos()
    
    if datos:
        # Conversión a DataFrame de Pandas para una óptima visualización en Streamlit
        df = pd.DataFrame(datos)
        
        # Mensaje de estado exitoso
        str.success("🔌 Conexión exitosa con la base de datos MySQL en Aiven.")
        
        # Mostrar métricas simples como ampliación opcional
        str.metric(label="Total de registros detectados", value=len(df))
        
        # Visualización de los datos estructurados
        str.subheader("📋 Registros de la Tabla")
        str.dataframe(df, use_container_width=True)
    else:
        str.info("Conexión realizada, pero la tabla especificada no contiene registros actualmente.")

except Exception as e:
    # Manejo estructurado de excepciones de conexión
    str.error("❌ Error crítico de conexión: No se pudo establecer enlace con Aiven MySQL.")
    str.exception(e)