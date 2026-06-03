# 🎯 Face Recognition Attendance System

An AI-powered web application that automates attendance marking using real-time face recognition. Built with **FastAPI, React, and OpenCV**, this system allows admins to manage student datasets and track attendance seamlessly.

---

## 🚀 Features

### 🔐 Authentication

* Secure **Admin Login (JWT-based)**
* Protected routes for dataset management

### 📸 Dataset Management

* Upload multiple student images
* View images in admin gallery
* Delete images (auto-removes recognition)

### 🤖 Face Recognition

* Real-time face detection via webcam
* Matches faces with trained dataset
* Returns student name instantly

### 📊 Attendance System

* Automatically marks attendance
* Stores data in CSV file
* Prevents duplicate entries

---

## 🛠️ Tech Stack

| Layer    | Technology                       |
| -------- | -------------------------------- |
| Frontend | React (Vite)                     |
| Backend  | FastAPI                          |
| AI/ML    | face_recognition, OpenCV         |
| Auth     | JWT (python-jose)                |
| Storage  | Local file system (Images + CSV) |

---

## 📂 Project Structure

```
face-recognition-attendance/
│
├── backend/
│   ├── main.py
│   ├── ImagesAttendance/
│   └── Attendance.csv
│
├── frontend/
│   ├── src/
│   └── package.json
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### 🔧 Backend Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run server
python -m uvicorn main:app --reload
```

Backend runs at:
👉 http://localhost:8000

---

### 💻 Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:
👉 http://localhost:5173

---

## 🔐 Admin Credentials

```
Username: admin
Password: admin123
```

---

## 🔌 API Endpoints

| Method | Endpoint                 | Description            |
| ------ | ------------------------ | ---------------------- |
| POST   | /login                   | Admin login            |
| GET    | /admin/images            | Get all dataset images |
| DELETE | /admin/delete/{filename} | Delete image           |
| POST   | /upload                  | Upload images          |
| POST   | /recognize-live          | Recognize face         |

---

## 🧠 How It Works

1. Admin uploads student images
2. System encodes faces using `face_recognition`
3. Encodings stored in memory
4. Webcam captures live frame
5. Face matched with dataset
6. Attendance marked automatically

---

## 📸 Screenshots (Add Later)

* Login Page
* Admin Gallery
* Live Recognition

---

## 🔥 Key Highlights

* ⚡ Real-time AI inference
* 🔄 Auto retraining after dataset update
* 🔐 Secure API with JWT
* 🌐 Full-stack integration

---

## 🚀 Future Improvements

* 📊 Attendance dashboard (charts)
* ☁️ Cloud deployment (AWS / Render)
* 🧑‍🤝‍🧑 Multi-user roles
* 📱 Mobile-friendly UI
* 🗃️ Database integration (MongoDB / PostgreSQL)

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Shamruth Sivamani**

---

⭐ If you like this project, don’t forget to star the repo!
