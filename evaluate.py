import tensorflow as tf
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np

DATASET_DIR = "dataset/eye_dataset"
MODEL_PATH = "models/eye_state_model.keras"

dataset = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR,
    image_size=(64, 64),
    color_mode="grayscale",
    batch_size=32,
    shuffle=False
)

class_names = dataset.class_names

dataset = dataset.map(
    lambda x, y: (x / 255.0, y)
)

model = tf.keras.models.load_model(MODEL_PATH)

y_true = np.concatenate([y.numpy() for x, y in dataset])
predictions = model.predict(dataset)

y_pred = (predictions.flatten() >= 0.5).astype(int)

print("\nClass Names:", class_names)
print("\nClassification Report:")
print(classification_report(
    y_true,
    y_pred,
    target_names=class_names
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred))