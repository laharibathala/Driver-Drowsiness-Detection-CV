import cv2

from backend.eye_detector import EyeDetector
from backend.prediction import EyePredictor
from backend.drowsiness_logic import DrowsinessLogic
from backend.alarm_manager import AlarmManager


class DrowsinessVideoProcessor:

    def __init__(self, alarm_event=None):

        self.alarm_event = alarm_event

        self.eye_detector = EyeDetector()
        self.predictor = EyePredictor()
        self.logic = DrowsinessLogic(threshold=2.0)
        self.alarm = AlarmManager()

        print("Video Processor Initialized Successfully!")

    def crop_eye(self, gray, points):

        height, width = gray.shape[:2]

        x_values = [point[0] for point in points]
        y_values = [point[1] for point in points]

        x1 = max(0, min(x_values) - 5)
        x2 = min(width, max(x_values) + 5)

        y1 = max(0, min(y_values) - 5)
        y2 = min(height, max(y_values) + 5)

        return gray[y1:y2, x1:x2]

    def process_frame(self, frame):

        image = frame.copy()

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        eyes = self.eye_detector.detect_eyes(image)

        if eyes is None:

            self.logic.reset()
            self.alarm.stop()

            if self.alarm_event:
                self.alarm_event.clear()

            cv2.putText(
                image,
                "Face Not Detected",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

            return image

        left_eye_image = self.crop_eye(
            gray,
            eyes["left_eye"]
        )

        right_eye_image = self.crop_eye(
            gray,
            eyes["right_eye"]
        )

        left_status = self.predictor.predict(left_eye_image)
        right_status = self.predictor.predict(right_eye_image)

        for points in [eyes["left_eye"], eyes["right_eye"]]:

            for point in points:

                cv2.circle(
                    image,
                    point,
                    2,
                    (0, 255, 0),
                    -1
                )

        if left_status is not None and right_status is not None:

            drowsy = self.logic.check_drowsiness(
                left_status,
                right_status
            )

            if drowsy:

                self.alarm.start()

                if self.alarm_event:
                    self.alarm_event.set()

                cv2.putText(
                    image,
                    "DROWSINESS ALERT!",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    3
                )

            else:

                self.alarm.stop()

                if self.alarm_event:
                    self.alarm_event.clear()

            cv2.putText(
                image,
                f"Left Eye: {left_status}",
                (30, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

            cv2.putText(
                image,
                f"Right Eye: {right_status}",
                (30, 135),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

        else:

            self.logic.reset()
            self.alarm.stop()

            if self.alarm_event:
                self.alarm_event.clear()

        return image

    def close(self):

        self.logic.reset()
        self.alarm.stop()

        if self.alarm_event:
            self.alarm_event.clear()

        self.eye_detector.close()

        print("Video Processor Closed Successfully!")
