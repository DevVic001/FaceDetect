👁️ FaceLandmarkDetect — Real-time Face Landmark Detection using OpenCV & face_recognition

This project detects and visualizes facial landmarks (like eyes, nose, and mouth) in both static images and live webcam video feeds using OpenCV and the face_recognition library.

It draws precise facial landmark points for every detected face in real time.

🚀 Features

✅ Detects facial landmarks using deep learning (cnn model)

✅ Works with both images and webcam feeds

✅ Displays each facial feature (eyes, nose, mouth, jawline, etc.)

✅ Visualizes landmark points dynamically using OpenCV circles

✅ Simple, modular Python script — easy to extend

🧰 Technologies Used

Python 3.10+

OpenCV (cv2)

face_recognition

NumPy

dlib (backend for face recognition)

os

⚙️ Setup Instructions
1. Clone the repository
git clone https://github.com/DevVic001/FaceDetect.git
cd FaceLandmarkDetect

2. Create and activate a virtual environment
python -m venv face_env
face_env\Scripts\activate     # Windows
# or
source face_env/bin/activate  # macOS/Linux

3. Install dependencies
pip install -r requirements.txt


If you don’t have a requirements.txt yet, create one with:

pip freeze > requirements.txt

4. Folder Setup

Ensure your project structure looks like this:

FaceLandmarkDetect/
├── known_faces/
│   └── group.png           # sample image
├── main.py
├── requirements.txt
├── .gitignore
└── README.md


Place your input image (e.g., group.png) inside the known_faces/ folder.

▶️ Run the Program
python main.py


The program will:

Load the sample image (known_faces/group.png)

Detect and mark all facial landmarks in it

Open your webcam and display real-time landmark detection

Press 'q' to quit

🧩 Example Output

Green points over the eyes, mouth, and jawline

Live webcam feed showing real-time landmark detection

Reference image (group.png) with landmarks drawn

🛠️ Troubleshooting

Dlib Installation Error:
If you face issues installing dlib, run:

pip install cmake
pip install dlib


Or use a prebuilt wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/

⚡ Future Enhancements

Add face recognition (match live faces with known images)

Add region blurring for privacy protection

Save processed frames to disk

Add GUI for toggling features (blur/landmarks)

📜 License

This project is licensed under the MIT License — free to use, modify, and distribute with attribution.

👨‍💻 Author

Victor Emmy
Senior Software Developer | AI & Computer Vision Enthusiast
📧 victoremmy1876@gmail.com

🌐 https://github.com/DevVic001/