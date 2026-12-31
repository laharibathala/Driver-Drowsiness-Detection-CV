
import threading
import cv2

from streamlit_webrtc import VideoProcessorBase
from backend.video_processor import DrowsinessVideoProcessor


# Shared signal between video detection and browser audio
alarm_event = threading.Event()


class DrowsinessDetector(VideoProcessorBase):

    def __init__(self):
        self.processor = DrowsinessVideoProcessor(
            alarm_event=alarm_event
        )
        print("Streamlit Webcam Backend Connected Successfully!")

    def recv(self, frame):
        image = frame.to_ndarray(format="bgr24")
        image = cv2.flip(image, 1)

        processed_image = self.processor.process_frame(image)

        return frame.from_ndarray(
            processed_image,
            format="bgr24"
        )

    def __del__(self):
        try:
            self.processor.close()
        except Exception:
            pass
