# 🚗 Driver Drowsiness Detection System

### Real-Time Computer Vision-Based Driver Safety Monitoring

< 

## 🌐 Project Links

| Platform | Link |

| 🚀 Live Streamlit Application | [Open Live Demo](https://driver-drowsiness-detection-cv-zhymgyf3gbqcrqea3oq7tt.streamlit.app/) |
| 💻 GitHub Repository | [View Source Code](https://github.com/laharibathala/Driver-Drowsiness-Detection-CV) |

**Try the live application:**  
https://driver-drowsiness-detection-cv-zhymgyf3gbqcrqea3oq7tt.streamlit.app/

---

## 📌 Project Overview

The **Driver Drowsiness Detection System** is a real-time computer vision application designed to monitor a driver's eye movements and detect signs of drowsiness.

It uses MediaPipe for facial landmark detection and a Convolutional Neural Network (CNN) to classify eye states. When prolonged eye closure is detected, the system triggers a drowsiness alert with an audio alarm.

The application is developed using Python, OpenCV, TensorFlow, and Streamlit and deployed on Streamlit Community Cloud.

## 🎯 Objectives

- Detect driver's eyes using facial landmarks.
- Classify eye states using a trained CNN model.
- Identify prolonged eye closure.
- Generate real-time drowsiness alerts.
- Provide live webcam monitoring through a web application.

## ✨ Features

- **Real-Time Detection:** Monitors the driver's eyes through a webcam.
- **Facial Landmark Detection:** Uses MediaPipe to identify eye regions.
- **CNN-Based Classification:** Predicts eye states.
- **Drowsiness Monitoring:** Detects prolonged eye closure.
- **Audio Alert:** Plays a browser-based alarm when drowsiness is detected.
- **Live Webcam Streaming:** Uses Streamlit-WebRTC.
- **Interactive Dashboard:** Built using Streamlit.
- **Cloud Deployment:** Accessible through a web browser.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| OpenCV | Image processing |
| MediaPipe | Facial landmark detection |
| TensorFlow / Keras | CNN model and prediction |
| NumPy | Numerical operations |
| Streamlit | Web application |
| Streamlit-WebRTC | Real-time webcam and audio streaming |
| Pygame | Audio alarm support |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Deployment |

## ⚙️ Project Workflow

1. Capture live video from the webcam.
2. Detect facial landmarks using MediaPipe.
3. Extract the left and right eye regions.
4. Preprocess eye images.
5. Predict eye states using the trained CNN model.
6. Monitor eye closure duration.
7. Trigger an alert when prolonged eye closure is detected.
8. Display processed video and browser audio alarm.

## 📂 Project Structure

```text
Driver_Drowsiness_Detection_CV/
│
├── backend/
│   ├── eye_detector.py
│   ├── prediction.py
│   ├── drowsiness_logic.py
│   ├── alarm_manager.py
│   ├── video_processor.py
│   └── browser_alarm.py
│
├── models/
│   └── eye_state_model.h5
│
├── dataset/
│
├── streamlit_app.py
├── webrtc_detector.py
├── requirements.txt
├── packages.txt
├── alarm.wav
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/laharibathala/Driver-Drowsiness-Detection-CV.git
```

### 2. Navigate to the project folder

```bash
cd Driver-Drowsiness-Detection-CV
```

### 3. Create a virtual environment

```bash
python -m venv myenv
```

### 4. Activate the virtual environment

For Windows:

```bash
myenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run streamlit_app.py
```

The application will open at:

```text
http://localhost:8501
```

## 🔔 How It Works

1. Open the live application.
2. Allow camera and microphone permissions.
3. Start live webcam monitoring.
4. The system detects the eyes and predicts their states.
5. If both eyes remain closed beyond the configured threshold, a drowsiness alert is triggered.
6. The browser plays an audio alarm.

## 🌐 Deployment

This project is deployed using **Streamlit Community Cloud**.

**Live Application:**  
https://driver-drowsiness-detection-cv-zhymgyf3gbqcrqea3oq7tt.streamlit.app/

**Deployment Platform:** Streamlit Community Cloud

**Source Code:**  
https://github.com/laharibathala/Driver-Drowsiness-Detection-CV

## 🔮 Future Enhancements

- Improve model accuracy using a larger and more diverse dataset.
- Add yawning detection.
- Include head-pose estimation.
- Track additional driver fatigue indicators.
- Develop a mobile-friendly interface.
- Improve detection under different lighting conditions.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes. It is a prototype and is not a certified vehicle safety system. It should not replace responsible driving practices or commercial driver-monitoring safety equipment.

## 👩‍💻 Author

**Lahari**

- GitHub: [laharibathala](https://github.com/laharibathala)
- LinkedIn: [B. Lahari](https://www.linkedin.com/in/b-lahari-3a5950381/)

---

⭐ If you find this project interesting, consider giving the repository a star!

**🚀 Explore the Live Demo:**  
[Driver Drowsiness Detection – Streamlit App](https://driver-drowsiness-detection-cv-zhymgyf3gbqcrqea3oq7tt.streamlit.app/)
