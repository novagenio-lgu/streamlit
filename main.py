import streamlit as st
import requests
from urllib.parse import quote

# Configuración de la aplicación
st.set_page_config(
    page_title="Front StreamLit - CloudFlare FastAPI Client",
    page_icon="🚀",
    layout="centered"
)
st.image("steam.png", use_container_width=True)
# Endpoint de Cloudflare
API_URL = "https://fastapi-worker.novagenio.workers.dev/hi"

# Interfaz
st.title("🚀 Front StreamLit - CloudFlare FastAPI Client")
st.write("Introduce tu nombre para consultar la API desplegada en Cloudflare Workers.")

# Entrada del nombre
nombre = st.text_input(
    "Nombre",
    placeholder="Ej. Leonardo da Vinci",
)

# Botón para enviar
if st.button("Enviar", type="primary"):

    if not nombre.strip():
        st.warning("Introduce un nombre antes de continuar.")

    else:
        try:
            # Construir URL codificando espacios y caracteres especiales
            nombre_url = quote(nombre.strip(), safe="")
            url = f"{API_URL}/{nombre_url}"

            # Ejecutar petición GET
            with st.spinner("Consultando FastAPI..."):
                response = requests.get(
                    url,
                    headers={"accept": "*/*"},
                    timeout=30
                )

            # Comprobar respuesta HTTP
            response.raise_for_status()

            # Intentar interpretar JSON
            try:
                resultado = response.json()
            except ValueError:
                resultado = response.text

            st.success("Respuesta recibida correctamente")

            # Mostrar respuesta en un desplegable
            with st.expander("Ver respuesta de FastAPI", expanded=True):
                if isinstance(resultado, (dict, list)):
                    st.json(resultado)
                else:
                    st.write(resultado)

                st.caption(f"HTTP Status: {response.status_code}")
                st.code(url, language="text")

        except requests.exceptions.HTTPError as e:
            st.error(f"Error HTTP: {e}")
            st.code(response.text)

        except requests.exceptions.RequestException as e:
            st.error(f"No se pudo conectar con la API: {e}")
