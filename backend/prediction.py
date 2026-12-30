
import cv2
import numpy as np
import tensorflow as tf


class EyePredictor:

    def __init__(self, model_path="models/eye_state_model.keras"):

        self.model = tf.keras.models.load_model(model_path)

        print("CNN Eye Prediction Model Loaded Successfully!")

    def predict(self, eye_image):

        if eye_image is None or eye_image.size == 0:
            return None

        # Convert to grayscale
        if len(eye_image.shape) == 3:
            eye_image = cv2.cvtColor(
                eye_image,
                cv2.COLOR_BGR2GRAY
            )

        # Resize image
        eye_image = cv2.resize(eye_image, (64, 64))

        # Normalize pixel values
        eye_image = eye_image.astype("float32") / 255.0

        # Reshape for CNN
        eye_image = np.expand_dims(
            eye_image,
            axis=(0, -1)
        )

        # Model prediction
        probability = float(
            self.model.predict(eye_image, verbose=0)[0][0]
        )

        if probability >= 0.5:
            return "Open"

        return "Closed"
