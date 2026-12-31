
import streamlit as st

from streamlit_webrtc import webrtc_streamer, WebRtcMode

from webrtc_detector import DrowsinessDetector, alarm_event
from backend.browser_alarm import BrowserAlarmProcessor


st.set_page_config(
    page_title="Driver Drowsiness Detection",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Driver Drowsiness Detection System")
st.subheader("Real-Time Computer Vision Based Safety Monitoring")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Project Overview",
        "Model Performance",
        "Live Drowsiness Detection",
        "About Project"
    ]
)

if page == "Home":

    st.header("Welcome to Driver Safety Monitoring")

    st.write("""
    This application detects driver drowsiness using
    Computer Vision and Deep Learning.

    The system monitors eye movements through a webcam
    and triggers an alarm when both eyes remain closed
    for 2 seconds.
    """)

    col1, col2 = st.columns(2)

    col1.metric("Training Accuracy", "99.22%")
    col2.metric("Validation Accuracy", "99.31%")

    st.success("Dashboard is ready!")

elif page == "Project Overview":

    st.header("Project Overview")

    st.write("""
    The project uses MediaPipe to detect facial landmarks
    and a CNN model to classify eye states as Open or Closed.

    When both eyes remain closed for 2 seconds,
    an audio alarm is activated.
    """)

    st.subheader("Technologies")

    st.write("""
    - Python
    - OpenCV
    - TensorFlow / CNN
    - MediaPipe
    - Streamlit
    - Streamlit-WebRTC
    - Pygame
    """)

elif page == "Model Performance":

    st.header("Model Performance")

    st.metric("Training Accuracy", "99.22%")
    st.metric("Validation Accuracy", "99.31%")

    st.info(
        "These are the original training results, "
        "not independent real-world test results."
    )

elif page == "Live Drowsiness Detection":

    st.header("🎥 Live Webcam Monitoring")

    st.warning("""
    Allow camera and microphone access when your browser asks.
    The microphone audio is processed to provide the alarm
    and is not recorded or stored by this application.
    """)

    webrtc_streamer(
        key="drowsiness-detection",
        mode=WebRtcMode.SENDRECV,

        video_processor_factory=DrowsinessDetector,

        audio_processor_factory=lambda: BrowserAlarmProcessor(
            alarm_event
        ),

        media_stream_constraints={
            "video": True,
            "audio": True
        },

        async_processing=True
    )

elif page == "About Project":

    st.header("About the Project")

    st.write("""
    Driver Drowsiness Detection is a real-time computer
    vision project designed to identify signs of driver
    fatigue and provide an audio warning.

    Developed using Python, CNN, OpenCV, MediaPipe
    and Streamlit.
    """)
