import streamlit as st
import cv2
import av

from streamlit_webrtc import webrtc_streamer

st.set_page_config(page_title="Webcam OpenCV")

st.title("📷 Webcam + OpenCV")

def video_frame_callback(frame):
    img = frame.to_ndarray(format="bgr24")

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

webrtc_streamer(
    key="webcam",
    video_frame_callback=video_frame_callback
)
