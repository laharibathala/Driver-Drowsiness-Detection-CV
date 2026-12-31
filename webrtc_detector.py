
import threading
import cv2

from streamlit_webrtc import VideoProcessorBase
from backend.video_processor import DrowsinessVideoProcessor


# Shared alarm signal between video and audio processors
alarm_event = threading.Event()


class DrowsinessDetector(VideoProcessorBase):

    def __init__(self):
        self.processor = DrowsinessVideoProcessor(
            alarm_event=alarm_event
        )

        print("Streamlit Webcam Backend Connected Successfully!")

    def recv(self, frame):

        # Convert WebRTC frame to OpenCV image
        image = frame.to_ndarray(format="bgr24")

        # Flip webcam image horizontally
        image = cv2.flip(image, 1)

        # Process face and eye detection
        processed_image = self.processor.process_frame(image)

        # Return processed video frame
        return frame.from_ndarray(
            processed_image,
            format="bgr24"
        )

    def __del__(self):

        try:
            self.processor.close()

        except Exception:
            pass
