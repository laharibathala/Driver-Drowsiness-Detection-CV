
import cv2
import mediapipe as mp
import tensorflow as tf
import numpy as np
import time
import pygame
import os

# ==========================================
# 1. LOAD TRAINED CNN MODEL
# ==========================================

MODEL_PATH = "models/eye_state_model.keras"
ALARM_PATH = "alarm.wav"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("CNN model not found: " + MODEL_PATH)

if not os.path.exists(ALARM_PATH):
    raise FileNotFoundError("Alarm file not found: " + ALARM_PATH)

print("Loading CNN model...")

model = tf.keras.models.load_model(MODEL_PATH)

print("CNN model loaded successfully!")


# ==========================================
# 2. INITIALIZE ALARM
# ==========================================

pygame.mixer.init()
pygame.mixer.music.load(ALARM_PATH)


# ==========================================
# 3. INITIALIZE MEDIAPIPE
# ==========================================

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


# ==========================================
# 4. EYE LANDMARK INDICES
# ==========================================

LEFT_EYE = [33, 133, 159, 145]
RIGHT_EYE = [362, 263, 386, 374]


# ==========================================
# 5. INITIALIZE WEBCAM
# ==========================================

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    face_mesh.close()
    pygame.quit()
    raise RuntimeError(
        "Cannot access webcam. Check camera permissions."
    )


# ==========================================
# 6. DROWSINESS SETTINGS
# ==========================================

closed_start_time = None
DROWSY_TIME = 2.0

print("\nDriver Drowsiness Detection Started!")
print("Press Q to quit.")


# ==========================================
# 7. REAL-TIME DETECTION LOOP
# ==========================================

try:

    while True:

        # Capture webcam frame
        ret, frame = cap.read()

        if not ret:
            print("Failed to capture webcam frame.")
            break

        frame = cv2.flip(frame, 1)

        eye_predictions = []

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Detect face landmarks
        results = face_mesh.process(rgb_frame)

        if results.multi_face_landmarks:

            h, w, _ = frame.shape

            for face_landmarks in results.multi_face_landmarks:

                for eye_indices in [LEFT_EYE, RIGHT_EYE]:

                    # Get eye landmark coordinates
                    points = [
                        (
                            int(face_landmarks.landmark[i].x * w),
                            int(face_landmarks.landmark[i].y * h)
                        )
                        for i in eye_indices
                    ]

                    x_values = [p[0] for p in points]
                    y_values = [p[1] for p in points]

                    # Crop eye region
                    x1 = max(0, min(x_values) - 10)
                    y1 = max(0, min(y_values) - 10)
                    x2 = min(w, max(x_values) + 10)
                    y2 = min(h, max(y_values) + 10)

                    eye = frame[y1:y2, x1:x2]

                    if eye.size == 0:
                        continue

                    # Preprocess eye image
                    eye_gray = cv2.cvtColor(
                        eye,
                        cv2.COLOR_BGR2GRAY
                    )

                    eye_resized = cv2.resize(
                        eye_gray,
                        (64, 64)
                    )

                    eye_input = (
                        eye_resized.astype("float32") / 255.0
                    )

                    eye_input = np.expand_dims(
                        eye_input,
                        axis=-1
                    )

                    eye_input = np.expand_dims(
                        eye_input,
                        axis=0
                    )

                    # CNN prediction
                    prediction = model.predict(
                        eye_input,
                        verbose=0
                    )[0][0]

                    # Model classes:
                    # Closed = 0
                    # Open = 1

                    if prediction >= 0.5:
                        eye_state = "Open"
                        label_color = (0, 255, 0)
                    else:
                        eye_state = "Closed"
                        label_color = (0, 0, 255)

                    eye_predictions.append(eye_state)

                    # Draw eye rectangle
                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        label_color,
                        2
                    )

                    # Display eye state
                    cv2.putText(
                        frame,
                        eye_state,
                        (x1, max(20, y1 - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        label_color,
                        2
                    )

        # ==================================
        # 8. DROWSINESS DETECTION
        # ==================================

        if len(eye_predictions) == 2 and all(
            state == "Closed"
            for state in eye_predictions
        ):

            if closed_start_time is None:
                closed_start_time = time.time()

            closed_duration = (
                time.time() - closed_start_time
            )

            if closed_duration >= DROWSY_TIME:

                cv2.putText(
                    frame,
                    "DROWSINESS ALERT!",
                    (30, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    3
                )

                # Start continuous alarm
                if not pygame.mixer.music.get_busy():
                    pygame.mixer.music.play(-1)

            else:

                cv2.putText(
                    frame,
                    "Eyes Closed",
                    (30, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 165, 255),
                    2
                )

        else:

            closed_start_time = None

            # Stop alarm when eyes open
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()

        # ==================================
        # 9. DISPLAY STATUS
        # ==================================

        if len(eye_predictions) == 2:

            if all(state == "Open" for state in eye_predictions):
                status = "Status: Normal"
                status_color = (0, 255, 0)

            elif all(state == "Closed" for state in eye_predictions):
                status = "Status: Eyes Closed"
                status_color = (0, 165, 255)

            else:
                status = "Status: Attention"
                status_color = (0, 255, 255)

        else:
            status = "Status: Face/Eyes Not Detected"
            status_color = (0, 255, 255)

        cv2.putText(
            frame,
            status,
            (20, frame.shape[0] - 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            status_color,
            2
        )

        # Show webcam window
        cv2.imshow(
            "Driver Drowsiness Detection System",
            frame
        )

        # Press Q to quit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    # ==================================
    # 10. RELEASE RESOURCES
    # ==================================

    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()

    cap.release()
    face_mesh.close()
    cv2.destroyAllWindows()
    pygame.quit()

    print("\nDriver Drowsiness Detection Stopped!")
