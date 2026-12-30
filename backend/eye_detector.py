
import cv2
import mediapipe as mp

class EyeDetector:

    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh

        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.LEFT_EYE = [33, 133, 159, 145]
        self.RIGHT_EYE = [362, 263, 386, 374]

    def detect_eyes(self, frame):

        height, width = frame.shape[:2]

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.face_mesh.process(rgb_frame)

        if not results.multi_face_landmarks:
            return None

        landmarks = results.multi_face_landmarks[0].landmark

        left_points = [
            (
                int(landmarks[i].x * width),
                int(landmarks[i].y * height)
            )
            for i in self.LEFT_EYE
        ]

        right_points = [
            (
                int(landmarks[i].x * width),
                int(landmarks[i].y * height)
            )
            for i in self.RIGHT_EYE
        ]

        return {
            "left_eye": left_points,
            "right_eye": right_points
        }

    def close(self):
        self.face_mesh.close()
