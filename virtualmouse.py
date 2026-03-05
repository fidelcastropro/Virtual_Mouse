import cv2 as cv
import numpy as np
import mediapipe as mp
from math import hypot
import pyautogui
from pynput.mouse import Button, Controller
import threading
import tkinter as tk
from tkinter import messagebox

mouse = Controller()
screenWidth, screenHeight = pyautogui.size()
running = False  # Global flag to control webcam loop

def calculate_Angle(fingerPoints):
    if len(fingerPoints) == 3:
        a, b, c = fingerPoints
        radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
        angle = np.abs(np.degrees(radians))
        return angle
    return None

def moveMouse(allLandmarks):
    index_Finger_Tip = allLandmarks[8]
    x = index_Finger_Tip[0] * screenWidth * 1.5
    y = index_Finger_Tip[1] * screenHeight * 1.5
    pyautogui.moveTo(x, y)

def calculate_Distance(landmark_list):
    if len(landmark_list) < 2:
        return 0
    (x1, y1) = (landmark_list[0][0] * screenWidth, landmark_list[0][1] * screenHeight)
    (x2, y2) = (landmark_list[1][0] * screenWidth, landmark_list[1][1] * screenHeight)
    return hypot((x2 - x1), (y2 - y1))

def detectGesture(allLandmarks, frame):
    if len(allLandmarks) >= 21:
        distPoints = [allLandmarks[4], allLandmarks[5]]
        indexFingerPoints = [allLandmarks[5], allLandmarks[6], allLandmarks[8]]
        middleFingerPoints = [allLandmarks[9], allLandmarks[10], allLandmarks[12]]

        if calculate_Distance(distPoints) < 50 and calculate_Angle(indexFingerPoints) > 90 and calculate_Angle(middleFingerPoints) > 90:
            cv.putText(frame, "Mouse movement", (10, 30), cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
            moveMouse(allLandmarks)
        elif calculate_Distance(distPoints) > 50 and calculate_Angle(indexFingerPoints) < 70 and calculate_Angle(middleFingerPoints) > 90:
            mouse.press(Button.left)
            mouse.release(Button.left)
            cv.putText(frame, "Left Click", (10, 30), cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
        elif calculate_Distance(distPoints) > 50 and calculate_Angle(indexFingerPoints) > 90 and calculate_Angle(middleFingerPoints) < 70:
            mouse.press(Button.right)
            mouse.release(Button.right)
            cv.putText(frame, "Right Click", (10, 30), cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
        elif calculate_Distance(distPoints) > 50 and calculate_Angle(indexFingerPoints) < 70 and calculate_Angle(middleFingerPoints) < 70:
            mouse.press(Button.left)
            mouse.release(Button.left)
            mouse.press(Button.left)
            mouse.release(Button.left)
            cv.putText(frame, "Double Click", (10, 30), cv.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)


mpHands = mp.solutions.hands
hands = mpHands.Hands(
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1,
    static_image_mode=False)
draw = mp.solutions.drawing_utils

def start_camera():
    global running
    running = True
    cam = cv.VideoCapture(0)

    while running and cam.isOpened():
        ret, frame = cam.read()
        if not ret:
            break
        frame = cv.flip(frame, 1)
        frameRGB = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        processed = hands.process(frameRGB)

        if processed.multi_hand_landmarks:
            handLms = processed.multi_hand_landmarks[0]
            draw.draw_landmarks(frame, handLms, mpHands.HAND_CONNECTIONS)
            landmarks = [(lm.x, lm.y) for lm in handLms.landmark]
            detectGesture(landmarks, frame)

        cv.imshow('Virtual Mouse - Press Q to Exit Window', frame)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv.destroyAllWindows()
    running = False

# GUI control
def on_start():
    if not running:
        threading.Thread(target=start_camera, daemon=True).start()

def on_stop():
    global running
    running = False
    messagebox.showinfo("Stopped", "Virtual mouse stopped.")

# Tkinter GUI
def create_gui():
    root = tk.Tk()
    root.title("Virtual Mouse Controller")
    root.geometry("300x200")
    root.resizable(False, False)

    title = tk.Label(root, text="Virtual Mouse", font=("Helvetica", 16))
    title.pack(pady=20)

    start_btn = tk.Button(root, text="Start", command=on_start, font=("Helvetica", 14), bg="green", fg="white", width=10)
    start_btn.pack(pady=10)

    stop_btn = tk.Button(root, text="End", command=on_stop, font=("Helvetica", 14), bg="red", fg="white", width=10)
    stop_btn.pack(pady=10)

    root.mainloop()

if __name__ == '__main__':
    create_gui()