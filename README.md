# Face Recognition Based Attendance System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![InsightFace](https://img.shields.io/badge/InsightFace-Face%20Recognition-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

A real-time face recognition attendance system built using **Computer Vision and Deep Learning**.  
The system detects faces through a webcam, extracts facial embeddings using InsightFace, compares them with registered users, and automatically records attendance.

---

## Overview

Traditional attendance systems are time-consuming and prone to errors. This project aims to automate attendance marking using facial recognition technology.

The system uses:

- Face detection
- Face embedding generation
- Facial feature comparison
- Automated attendance logging

The project demonstrates the practical application of **Artificial Intelligence, Computer Vision, and Automation**.

---

# Features

## Face Registration

- Captures a user's facial image through webcam
- Generates a unique facial embedding
- Stores the embedding securely in SQLite database


## Automatic Attendance

- Real-time face detection using webcam
- Matches detected faces with registered users
- Automatically marks attendance
- Stores timestamp of attendance


## Database Management

- SQLite based local database
- Stores user information and facial embeddings
- CSV attendance export


## Real-Time Processing

- Live camera feed
- Instant face recognition
- Optimized for CPU execution

---

# System Architecture


```
Webcam
   |
   |
   v
Face Detection
(InsightFace)
   |
   |
   v
Face Embedding Extraction
   |
   |
   v
Embedding Comparison
   |
   |
   v
Attendance Database
(SQLite + CSV)

```


---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Camera handling and image processing |
| InsightFace | Face recognition model |
| ONNX Runtime | Deep learning inference |
| NumPy | Mathematical operations |
| SQLite | Database storage |


---

# Project Structure

```
face-recognition-attendance-system
│
├── screenshots
│   ├── demo-attendance.png
│   ├── demo-registration.png
│   └── demo.gif
│
├── src
│   ├── attendance.py
│   ├── register.py
│   └── face_engine.py
│
├── README.md
├── requirements.txt
└── .gitignore

```

---

# Installation


## Clone Repository

```bash
git clone https://github.com/pranav-andhare/face-recognition-attendance-system.git
```

Move into project directory:

```bash
cd face-recognition-attendance-system
```


## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Usage


## 1. Register a Student

Run:

```bash
python src/register.py
```

Enter student name.

Press:

```
S
```

to capture and save face data.


---

## 2. Start Attendance System

Run:

```bash
python src/attendance.py
```

The webcam will start recognizing registered users.

Press:

```
Q
```

to exit.

---

# Demo


## Live Demonstration

![Face Recognition Attendance Demo](screenshots/demo.gif)


## Screenshots


### Registration

![Registration](screenshots/demo-registration.png)


### Attendance Detection

![Attendance](screenshots/demo-attendance.png)


---

# How It Works

1. Webcam captures live video frames.

2. InsightFace detects faces from the frame.

3. The model generates a numerical representation called a face embedding.

4. The embedding is compared with stored embeddings.

5. If the similarity score passes the threshold, attendance is marked.

---

# Future Improvements

## Software Improvements

- [ ] GUI dashboard
- [ ] Multiple camera support
- [ ] Excel attendance reports
- [ ] Cloud database integration


## AI Improvements

- [ ] Improve recognition accuracy
- [ ] Add liveness detection
- [ ] Deploy optimized inference using TensorRT


## Hardware Integration

- [ ] NVIDIA Jetson deployment
- [ ] Edge AI implementation
- [ ] IoT based attendance device


---

# Learning Outcomes

Through this project I explored:

- Computer Vision pipelines
- Deep learning inference
- Face recognition systems
- Database integration
- Real-time AI applications


---

# Author

**Pranav Andhare**

Automation and Robotics Engineering Student

Interested in:

- Artificial Intelligence
- Computer Vision
- Robotics
- Edge AI

---

# License

This project is created for educational and research purposes.