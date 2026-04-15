# Auth System 🔐

A full-stack authentication system with a **frontend** and **backend**, supporting user registration, login, and protected routes.

---

## 🚀 Features

* User Registration
* User Login
* Authentication with protected routes
* Frontend + Backend separation
* Clean and scalable structure

---

## 🛠️ Tech Stack

### Frontend

* React.js
* JavaScript
* CSS

### Backend

* Python
* FastAPI
* REST APIs

---

## 📁 Project Structure

```
auth-system/
│
├── backend/        # FastAPI backend
│
├── frontend/       # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── contexts/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.js
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/Aakash7377/auth-system.git
cd auth-system
```

---

### 2. Backend Setup

```
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend will run on:

```
http://127.0.0.1:8000
```

---

### 3. Frontend Setup

```
cd frontend
npm install
npm start
```

Frontend will run on:

```
http://localhost:3000
```

---

## 🔐 API Endpoints (Example)

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| POST   | /api/auth/register | Register new user |
| POST   | /api/auth/login    | Login user        |

---

## 🧪 Usage

1. Start backend server
2. Start frontend server
3. Open browser and test login/register

---

## 📌 Future Improvements

* JWT authentication
* Password hashing (bcrypt)
* Role-based access control
* Deployment (Docker / Cloud)

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first.

---

## 📄 License

This project is open-source and available under the MIT License.
