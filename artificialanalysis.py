
import streamlit as st
import requests
import pandas as pd


# --------------------------------------------------
# CONFIGURACIÓN
# --------------------------------------------------

API_URL = "https://fastapi-worker.novagenio.workers.dev/modelos"


st.set_page_config(
    page_title="Artificial Analysis - Models",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# CABECERA
# --------------------------------------------------

st.title("🤖 Artificial Analysis - Free Models")

st.markdown(
    """
    Consulta y compara modelos de inteligencia artificial
    utilizando los datos proporcionados por Artificial Analysis.
    """
)

st.divider()


# --------------------------------------------------
# CONSULTAR API
# --------------------------------------------------

@st.cache_data(ttl=300)
def get_models():

    response = requests.get(
        API_URL,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if data.get("status") != "success":
        raise ValueError(data.get("error", "Error consultando modelos"))

    return data


# --------------------------------------------------
# BOTÓN DE ACTUALIZACIÓN
# --------------------------------------------------

if st.button("🔄 Actualizar modelos"):

    get_models.clear()


# --------------------------------------------------
# MOSTRAR MODELOS
# --------------------------------------------------

try:

    data = get_models()

    models = data.get("models", [])

    if not models:

        st.warning("No se encontraron modelos.")

    else:

        # Convertir respuesta JSON a DataFrame
        df = pd.DataFrame(models)

        # Renombrar columnas
        df = df.rename(columns={
            "name": "Nombre del modelo",
            "intelligence_index": "Intelligence Index",
            "input_price_per_1m_tokens": "Precio entrada / 1M tokens",
            "output_price_per_1m_tokens": "Precio salida / 1M tokens"
        })

        # Seleccionar columnas
        columns = [
            "Nombre del modelo",
            "Intelligence Index",
            "Precio entrada / 1M tokens",
            "Precio salida / 1M tokens"
        ]

        df = df[columns]

        # Métricas superiores
        col1, col2 = st.columns(2)

        col1.metric(
            "Modelos disponibles",
            len(df)
        )

        col2.metric(
            "Fuente",
            "Artificial Analysis"
        )

        st.divider()

        # Tabla de modelos
        st.subheader("Modelos gratuitos disponibles")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Nombre del modelo": st.column_config.TextColumn(
                    "Nombre del modelo",
                    width="large"
                ),
                "Intelligence Index": st.column_config.NumberColumn(
                    "Artificial Analysis Intelligence Index",
                    format="%.2f"
                ),
                "Precio entrada / 1M tokens": st.column_config.NumberColumn(
                    "Precio entrada / 1M tokens",
                    format="$%.4f"
                ),
                "Precio salida / 1M tokens": st.column_config.NumberColumn(
                    "Precio salida / 1M tokens",
                    format="$%.4f"
                )
            }
        )

        # Descargar datos
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Descargar modelos CSV",
            data=csv,
            file_name="artificial_analysis_models.csv",
            mime="text/csv"
        )

        st.caption(
            "Los precios se expresan en USD por millón de tokens. "
            "Los valores dependen de la información devuelta por la API."
        )

except requests.exceptions.RequestException as error:

    st.error(f"Error conectando con Cloudflare Worker: {error}")

except Exception as error:

    st.error(f"Error procesando los modelos: {error}")
