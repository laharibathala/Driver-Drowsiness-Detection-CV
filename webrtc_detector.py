
from streamlit_webrtc import VideoProcessorBase

from backend.video_processor import DrowsinessVideoProcessor


class DrowsinessDetector(VideoProcessorBase):

    def __init__(self):
        self.processor = DrowsinessVideoProcessor()

        print("Streamlit Webcam Backend Connected Successfully!")

    def recv(self, frame):

        image = frame.to_ndarray(format="bgr24")

        # Mirror webcam image
        import cv2
        image = cv2.flip(image, 1)

        # Process frame using backend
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
