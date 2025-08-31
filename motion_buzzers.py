import cv2
import time
import platform
import numpy as np

GPIO_AVAILABLE = False
try:
    import RPi.GPIO as GPIO
    GPIO_AVAILABLE = True
except ImportError:
    GPIO_AVAILABLE = False

def buzzer_on():
    if GPIO_AVAILABLE:
        GPIO.output(18, GPIO.HIGH)
    elif platform.system() == "Windows":
        import winsound
        winsound.Beep(1000, 200)

def buzzer_off():
    if GPIO_AVAILABLE:
        GPIO.output(18, GPIO.LOW)

def light_on():
    if GPIO_AVAILABLE:
        GPIO.output(23, GPIO.HIGH)

def light_off():
    if GPIO_AVAILABLE:
        GPIO.output(23, GPIO.LOW)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return

    if GPIO_AVAILABLE:
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(18, GPIO.OUT)
        GPIO.setup(23, GPIO.OUT)
        buzzer_off()
        light_off()

    ret, prev_frame = cap.read()
    if not ret:
        print("Error: Could not read first frame.")
        return
    
    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    prev_gray = cv2.GaussianBlur(prev_gray, (21, 21), 0)

    motion_frames_count = 0
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            frame_delta = cv2.absdiff(prev_gray, gray)
            thresh = cv2.threshold(frame_delta, 25, 255, cv2.THRESH_BINARY)[1]
            thresh = cv2.dilate(thresh, None, iterations=2)
            
            motion_present = False
            cnts, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            for c in cnts:
                if cv2.contourArea(c) > 500:
                    motion_present = True
                    (x, y, w, h) = cv2.boundingRect(c)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

            if motion_present:
                motion_frames_count += 1
            else:
                motion_frames_count = 0

            if motion_frames_count >= 3:
                buzzer_on()
                light_on()
                cv2.putText(frame, "MOTION DETECTED", (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            else:
                buzzer_off()
                light_off()
                cv2.putText(frame, "No Motion", (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow("Motion Detection", frame)
            
            prev_gray = gray
            
            if cv2.waitKey(10) == ord('q'):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        if GPIO_AVAILABLE:
            GPIO.cleanup()

if __name__ == "__main__":
    main()
