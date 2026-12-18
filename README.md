# ⚡ FitPulse AI — Real-Time Vision & Voice Gym Trainer

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.35-009688?style=for-the-badge&logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq%20Cloud-Ultra--Fast%20LLM-F55036?style=for-the-badge&logo=fastapi&logoColor=white)
[![CI](https://github.com/Shivamku19/Realtime-AI-Gym-Trainer/actions/workflows/ci.yml/badge.svg)](https://github.com/Shivamku19/Realtime-AI-Gym-Trainer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](./LICENSE)

<p align="center">
  <strong>An intelligent personal fitness assistant combining 33-point computer vision skeletal tracking with ultra-low latency Groq LLM voice coaching.</strong>
</p>

<p align="center">
  <a href="https://myrealtime-ai-gym-trainer.streamlit.app/" target="_blank">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Open in Streamlit">
  </a>
</p>

</div>

---

> 🚀 **Live Demo:** Experience FitPulse AI live in your browser at **[myrealtime-ai-gym-trainer.streamlit.app](https://myrealtime-ai-gym-trainer.streamlit.app/)**

---

## 🌟 Key Highlights

- **33-Point 3D Skeletal Tracking:** Powered by Google's MediaPipe Pose Landmarker running at real-time video frame rates.
- **Dynamic Angle & Biomechanics Engine:** Real-time trigonometric joint measurement for posture, depth, arching, and alignment.
- **Instant AI Verbal Coaching:** Groq-accelerated LLM generates sub-second correctional cues delivered via natural text-to-speech audio.
- **5 Comprehensive Workout Detectors:**
  - 🏋️ **Squats:** Knee angle depth check (<100° parallel threshold) & forward torso lean analysis.
  - 💪 **Push-ups:** Elbow flexion tracking & plank alignment (hip sag / pike detection).
  - 🦾 **Biceps Curls:** Elbow articulation angle, upper-arm drift detection & torso swing prevention.
  - 🏋️‍♂️ **Overhead Shoulder Press:** Overhead arm extension tracking & lumbar arch warning.
  - 🏃 **Lunges:** Front knee bend depth & torso balance monitoring.
- **Automated Rep & Set Counter:** Auto-increments reps and sets with smooth state transitions.
- **Client-Side Privacy:** All video frames are processed in-memory — your camera feed is never recorded or uploaded.
- **Analytics & History Tracking:** SQLite database records session metrics, duration, and rep counts per athlete profile.

---

## 🏗️ Architecture & Pipeline

```text
       ┌──────────────────────┐
       │     Webcam Feed      │
       └──────────┬───────────┘
                  │ (Frames @ 30 FPS)
                  ▼
       ┌──────────────────────┐
       │   Streamlit-WebRTC   │
       └──────────┬───────────┘
                  │ (RGB Array)
                  ▼
       ┌──────────────────────┐
       │ MediaPipe Landmarker │ ──> Tracks 33 3D Keypoints
       └──────────┬───────────┘
                  │ (Landmark Coordinates)
                  ▼
       ┌──────────────────────┐
       │ Joint Vector Math    │ ──> Computes Angles & Detects Form Flaws
       └──────────┬───────────┘
                  │ (Posture Issues / Rep Event)
                  ▼
       ┌──────────────────────┐
       │   Groq LLM Engine    │ ──> Generates 10-15 Word High-Energy Cue
       └──────────┬───────────┘
                  │ (Coaching Cue Text)
                  ▼
       ┌──────────────────────┐
       │   Google TTS Audio   │ ──> Converts to Spoken Voice Audio
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Live Audio Playback  │ ──> Spoken Aloud to the Athlete
       └──────────────────────┘
```

---

## 📊 Supported Exercises & Posture Rules

| Exercise | Primary Joints | Angle Range | Form Flaws Detected |
|---|---|---|---|
| **Squats** | Hip — Knee — Ankle | Down: `< 100°`<br>Up: `≥ 160°` | Shallow depth (`TOO HIGH`), Forward back lean (`< 130°`) |
| **Push-ups** | Shoulder — Elbow — Wrist | Down: `< 90°`<br>Up: `> 160°` | Hip sagging (`SAGGING`), Pike hips (`PIKED UP`), Bent spine |
| **Bicep Curls** | Shoulder — Elbow — Wrist | Up: `< 50°`<br>Down: `> 160°` | Torso swing (`SWINGING`), Elbow flare (`ELBOW DRIFTING`) |
| **Shoulder Press**| Shoulder — Elbow — Wrist | Up: `> 160°`<br>Down: `< 90°` | Incomplete extension, Excessive lumbar spine arch |
| **Lunges** | Hip — Knee — Ankle | Down: `< 100°`<br>Up: `> 160°` | Shallow step depth, Lateral torso imbalance |

---

## 📁 Repository Structure

```text
Realtime-AI-Gym-Trainer/
├── core/
│   └── base_exercise.py          # Abstract base class with trigonometric joint calculation
├── detectors/
│   ├── biceps_curl.py            # Bicep curl rep & swing detector
│   ├── lunges.py                 # Lunge depth & balance detector
│   ├── pushup.py                 # Push-up form & hip alignment detector
│   ├── shoulder_press.py         # Overhead press & back arch detector
│   └── squat.py                  # Squat depth & posture detector
├── ml_models/
│   └── pose_landmarker_full.task # Google MediaPipe 3D Pose neural network
├── services/
│   ├── auth/                     # Athlete login & theme styling
│   ├── coaching/                 # Groq LLM + gTTS audio feedback pipeline
│   ├── config/                   # WebRTC STUN/TURN & exercise settings
│   ├── persistence/              # SQLite database repository
│   ├── tracking/                 # Session analytics & live metric sync
│   ├── ui/                       # Custom CSS & font injectors
│   └── vision/                   # Real-time WebRTC video frame processor
├── static/
│   ├── style.css                 # Dark theme cyberpunk UI styling
│   └── AdobeClean.otf            # Typography font
├── main.py                       # Application entry point
├── requirements.txt              # Production dependencies
└── .env.example                  # Environment configuration template
```

---

## ⚡ Quick Start & Installation

### 1. Prerequisites
- **Python 3.11** installed (recommended for MediaPipe binary wheel support).
- A working webcam.

### 2. Clone the Repository
```bash
git clone https://github.com/Shivamku19/Realtime-AI-Gym-Trainer.git
cd Realtime-AI-Gym-Trainer
```

### 3. Create & Activate Virtual Environment
```powershell
# Windows (PowerShell)
py -3.11 -m venv venv
.\venv\Scripts\activate

# Linux / macOS
python3.11 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup Environment Variables
Copy `.env.example` to `.env`:
```powershell
copy .env.example .env
```
Open `.env` and paste your free Groq API key:
```env
GROQ_API_KEY=gsk_your_groq_api_key_here
GROQ_MODEL=qwen/qwen3.8-27b
```
*(Get your free key at [console.groq.com](https://console.groq.com))*

---

## 🚀 Running the Application

Launch the Streamlit app:
```bash
streamlit run main.py
```

1. Navigate to `http://localhost:8501` in your browser.
2. Enter your athlete username to load your profile.
3. Select your target exercise, sets, and reps from the sidebar.
4. Click **Start Workout**, allow webcam access, and begin training!

---

## 🌐 Live Deployment

FitPulse AI is actively deployed on Streamlit Community Cloud:

👉 **[Launch Live App — myrealtime-ai-gym-trainer.streamlit.app](https://myrealtime-ai-gym-trainer.streamlit.app/)**

---

## 🛠️ Built With

- **[MediaPipe](https://developers.google.com/mediapipe):** Ultra-fast 3D skeletal pose landmark estimation.
- **[Streamlit](https://streamlit.io/):** Interactive web application UI framework.
- **[Streamlit-WebRTC](https://github.com/whitphx/streamlit-webrtc):** Low-latency browser webcam streaming.
- **[OpenCV](https://opencv.org/):** Frame processing, color space transforms, and visual overlays.
- **[Groq Cloud](https://groq.com/):** High-speed LLM inference for live verbal coaching.
- **[gTTS](https://gtts.readthedocs.io/):** Google Text-to-Speech audio synthesis.
- **[SQLite3](https://sqlite.org/):** Zero-configuration local database for workout history.

---

## 🧪 Running Tests

```bash
python -m unittest discover -s tests -v
```

---

## 👤 Author

**Shivam Kumar**
- GitHub: [@Shivamku19](https://github.com/Shivamku19)

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it for personal and commercial projects.
