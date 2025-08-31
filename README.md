# Motion Detector and Alert System

A real-time **motion detection system** with visual and audio alerts, compatible with both Raspberry Pi hardware and Windows environments. Ideal for security monitoring, lab experiments, or automated alert systems.

---

## Features

- **Real-time motion detection** using OpenCV.
- **Bounding box visualization** for moving objects.
- **Audio alerts** via buzzer (Raspberry Pi) or Windows beep.
- **Visual alerts** through an LED or GPIO-connected light.
- Configurable sensitivity through contour area thresholds.
- Cross-platform support: Raspberry Pi (RPi.GPIO) or Windows (winsound).

---

## Requirements

- Python 3.x  
- OpenCV (cv2)  
- NumPy (numpy)  
- Raspberry Pi GPIO library (RPi.GPIO, optional)  

Install dependencies:

\`\`\`bash
pip install opencv-python numpy
\`\`\`

For Raspberry Pi:

\`\`\`bash
pip install RPi.GPIO
\`\`\`

---

## Usage

1. Clone the repository:

\`\`\`bash
git clone https://github.com/Rahitya86/Motion-Detector-and-Alert-System.git
cd Motion-Detector-and-Alert-System
\`\`\`

2. Run the script:

\`\`\`bash
python motion_buzzers.py
\`\`\`

3. Press **\`q\`** to quit the application.

---

## How It Works

1. Captures frames from a webcam.
2. Converts frames to grayscale and applies Gaussian blur to reduce noise.
3. Compares current and previous frames to detect motion.
4. If motion persists over **3 consecutive frames**:
   - Activates buzzer and light (GPIO or Windows beep).
   - Displays **"MOTION DETECTED"** on the video feed.
5. Otherwise, deactivates alerts and displays **"No Motion"**.

---

## Hardware Setup (Raspberry Pi)

- **Buzzer:** GPIO Pin 18  
- **Light/LED:** GPIO Pin 23  

> Windows users do not require hardware connections.

---

## Notes

- Adjust motion sensitivity by modifying \`cv2.threshold\` and \`cv2.contourArea\` values.  
- Ensure the webcam is accessible and not used by another application.  
- On Raspberry Pi, run with elevated privileges if accessing GPIO:

\`\`\`bash
sudo python3 motion_buzzers.py
\`\`\`

---

## License

This project is licensed under the MIT License.
EOL
