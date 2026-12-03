import streamlit as st
import cv2
import av

from streamlit_webrtc import webrtc_streamer

st.set_page_config(page_title="Webcam OpenCV")

st.title("📷 Webcam + Captura")

if "foto" not in st.session_state:
    st.session_state.foto = None

if "ultimo_frame" not in st.session_state:
    st.session_state.ultimo_frame = None


def video_frame_callback(frame):
    img = frame.to_ndarray(format="bgr24")

    st.session_state.ultimo_frame = img.copy()

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    result = cv2.cvtColor(
        gray,
        cv2.COLOR_GRAY2BGR
    )

    return av.VideoFrame.from_ndarray(
        result,
        format="bgr24"
    )


col1, col2 = st.columns(2)

with col1:
    webrtc_streamer(
        key="webcam",
        video_frame_callback=video_frame_callback,
    )

    if st.button("📸 Capturar"):

        if st.session_state.ultimo_frame is not None:
            st.session_state.foto = cv2.cvtColor(
                st.session_state.ultimo_frame,
                cv2.COLOR_BGR2RGB
            )

with col2:

    st.subheader("Fotografía")

    if st.session_state.foto is not None:
        st.image(
            st.session_state.foto,
            use_container_width=True
        )
    else:
        st.info("Pulsa Capturar")
