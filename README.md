# SIGHTSAFE-INDIA 🚦

### An Uncertainty-Aware Monocular Vision Framework for Preliminary Overtaking Visibility Assessment on Indian Rural Highways

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)](https://opencv.org/)
[![YOLO](https://img.shields.io/badge/YOLO-Object%20Detection-purple.svg)](https://docs.ultralytics.com/)
[![Status](https://img.shields.io/badge/Status-Early%20Prototype-orange.svg)]()

## 🚀 Overview

SIGHTSAFE-INDIA is a computer vision research prototype focused on preliminary overtaking visibility assessment on Indian rural highways.

The project explores how monocular road video and AI-based vehicle detection can contribute to identifying potentially challenging visibility conditions in mixed-traffic environments.

The long-term objective is to develop an uncertainty-aware screening framework that combines visual perception, road-scene geometry, camera calibration, and relevant road-design criteria.

**Important:** The current implementation demonstrates vehicle detection and tracking. It does not yet calculate certified overtaking sight distance or provide real-world overtaking decisions.

## 🎯 Problem Statement

Overtaking on two-lane rural highways can become challenging when visibility is affected by road geometry, roadside obstructions, and mixed traffic.

Conventional road-safety assessments can require field measurements and engineering analysis. This project explores a computer-vision-assisted approach that may support preliminary screening and help identify locations requiring further investigation.

## 💡 Proposed Solution

SIGHTSAFE-INDIA explores a monocular vision pipeline:

1. Road video input.
2. AI-based vehicle detection.
3. Vehicle tracking across video frames.
4. Camera and road-plane calibration.
5. Preliminary visible-distance estimation.
6. Uncertainty assessment and quality checks.
7. Future comparison with applicable road-design criteria.

## 🧠 Technology Stack

- **Python** – Core programming
- **YOLO11** – Object detection
- **OpenCV** – Video processing and computer vision
- **NumPy** – Numerical operations
- **Pandas** – Detection data processing
- **Matplotlib** – Data visualization

## 📊 Current Prototype Results

The initial prototype was tested on a road video.

| Metric | Observed result |
|---|---:|
| Video frames processed | 724 |
| Detection records | 279 |
| Motorcycle detection records | 235 |
| Car detection records | 44 |
| Distinct tracking IDs | 14 |

These are frame-level detection records, not counts of unique vehicles. Tracking IDs are preliminary tracker outputs and have not been independently validated.

The prototype generates:
- An annotated road video with bounding boxes.
- A CSV file containing detection records.

## 🖥️ Project Structure

```text
SIGHTSAFE-INDIA/
│
├── data/
│   └── raw/
│       └── road_video.mp4
│
├── outputs/
│   ├── videos/
│   │   └── annotated_road.mp4
│   └── reports/
│       └── detections.csv
│
├── src/
│   ├── video_processor.py
│   ├── detector.py
│   ├── tracker.py
│   └── calibration.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

*The structure above describes the intended project organization; individual files and outputs may vary by version.*

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Harini-7907/SIGHTSAFE-INDIA.git
cd SIGHTSAFE-INDIA
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the input road video

Place your test video at:

```text
data/raw/road_video.mp4
```

### 5. Run the prototype

```bash
python src/video_processor.py
```

The annotated video and detection report are generated in the outputs directory.

## 🔬 Research Focus and Novelty Direction

The proposed research direction focuses on:

- Monocular vision for preliminary road visibility assessment.
- Mixed-traffic vehicle perception in Indian rural-road environments.
- Camera calibration and road-plane geometry.
- Explicit uncertainty estimation and reliability checks.
- A screening workflow that can flag cases for expert review.

The novelty of this integrated approach remains a research hypothesis and requires validation against existing literature, engineering measurements, and field data.

## 🛠️ Current Development Status

**Implemented:**
- Road video input.
- YOLO-based vehicle detection.
- Preliminary vehicle tracking.
- Annotated video generation.
- CSV detection report.

**Planned:**
- Camera calibration and ground-plane estimation.
- Metric distance estimation with independent ground-truth validation.
- Uncertainty quantification.
- Preliminary comparison with applicable IRC sight-distance criteria.
- Evaluation under different road, lighting, and obstruction conditions.

## ⚠️ Limitations and Safety

This is an early-stage research prototype, not a certified road-safety assessment system.

- Bounding boxes alone do not provide real-world distances.
- Metric estimation requires appropriate camera calibration and validation.
- Road curvature, gradients, occlusions, and lighting can affect reliability.
- The prototype does not issue overtaking commands or predict crashes.
- Any future screening output must be reviewed by qualified road-safety professionals.

## 🌍 Potential Applications

- Preliminary rural-road safety surveys.
- Identification of locations for detailed visibility assessment.
- Computer-vision-assisted road infrastructure research.
- Road-safety monitoring and academic research.

## 👩‍💻 Project Information

**Project:** SIGHTSAFE-INDIA  
**Theme:** Safer Speeds on Rural Roads and Highways  
**Domain:** Artificial Intelligence | Computer Vision | Road Safety  
**Project Lead:** Harini Sengottian

**GitHub Repository:**  
https://github.com/Harini-7907/SIGHTSAFE-INDIA

## 📌 Project Vision

To explore how accessible camera-based computer vision can support preliminary road-safety screening and contribute to safer rural highway infrastructure.

---

*Developed as a research prototype for the Road Safety Innovation Challenge & Hackathon 2027.*
