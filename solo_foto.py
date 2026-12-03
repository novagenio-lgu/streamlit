import streamlit as st

st.title("📷 Foto")

foto = st.camera_input("Haz una foto")

if foto:

    col1, col2 = st.columns(2)

    with col1:
        st.image(foto, caption="Original")

    with col2:
        st.image(foto, caption="Capturada")
