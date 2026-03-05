# 🖱️ Virtual Mouse using Hand Gestures

This project implements a **Virtual Mouse Controller using Computer Vision and Hand Gesture Recognition**.
The system uses a webcam to track hand landmarks and converts specific gestures into mouse actions such as:

* Cursor movement
* Left click
* Right click
* Double click

The project is built using **Python, OpenCV, and MediaPipe**.

---

# 📌 Features

* Move mouse cursor using **index finger movement**
* Perform **left click gesture**
* Perform **right click gesture**
* Perform **double click gesture**
* Real-time **hand tracking with MediaPipe**
* Simple **GUI interface using Tkinter**
* Start and stop the virtual mouse easily

---

# ⚙️ Technologies Used

* Python
* OpenCV
* MediaPipe
* PyAutoGUI
* pynput
* Tkinter
* NumPy

---

# 📁 Project Structure

```
virtual-mouse/
│
├── virtualmouse.py
└── README.md
```

* **virtualmouse.py** → Main program implementing gesture detection and mouse control.

---

# 🚀 How It Works

1. The webcam captures real-time video frames.
2. MediaPipe detects **hand landmarks** (21 key points).
3. Specific finger angles and distances are calculated.
4. Based on these gestures, corresponding mouse actions are triggered.

Gesture recognition uses:

* **Finger angles**
* **Distance between thumb and index finger**
* **Finger bending states**

---

# ✋ Supported Gestures

| Gesture                        | Action         |
| ------------------------------ | -------------- |
| Thumb close + fingers straight | Mouse Movement |
| Index finger bent              | Left Click     |
| Middle finger bent             | Right Click    |
| Index + Middle bent            | Double Click   |

---

# 💻 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/virtual-mouse.git
cd virtual-mouse
```

Install required dependencies:

```bash
pip install opencv-python mediapipe pyautogui pynput numpy
```

---

# ▶️ Run the Project

```bash
python virtualmouse.py
```

A GUI window will appear.

Press **Start** to activate the webcam and begin gesture control.

Press **End** to stop the virtual mouse.

---

# 🖥️ Requirements

* Python 3.7+
* Webcam
* Windows / Linux / Mac

---

# 🎯 Applications

This project demonstrates concepts used in:

* Human Computer Interaction (HCI)
* Computer Vision
* Gesture Recognition
* Touchless Interfaces
* Accessibility technologies

---

# 👨‍💻 Author

**Antony Fidel Castro A**

Information Technology Student
Interested in:

* Artificial Intelligence
* Computer Vision
* Full Stack Development
* Machine Learning

---

# ⭐ Support

If you found this project useful, consider giving the repository a **star ⭐ on GitHub**.
