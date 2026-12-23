# MediMind-AI 💊

**AI-Powered Medicine Reminder and Management System**

MediMind-AI is a web-based medicine management application designed to help users organize their medicines, receive voice reminders, track reminder history, and get general medicine-related information through an AI-powered chatbot.

## ✨ Features

- **User Registration and Login:** Secure user authentication using JWT.
- **Medicine Management:** Add, view, update, and delete medicine records.
- **Voice Reminders:** Receive spoken medicine reminders using Python text-to-speech.
- **Reminder History:** View previously triggered medicine reminders.
- **AI Medicine Chatbot:** Ask general medicine-related questions using the Groq API.
- **User-Specific Data:** Each user can access their own medicine records and reminder history.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| Frontend | React.js, Vite, HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | JWT, bcrypt |
| AI Integration | Groq API |
| Voice Reminders | pyttsx3, APScheduler |
| API Communication | Axios |
| Version Control | Git and GitHub |

## 📁 Project Structure

```text
MediMind-AI/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── utils/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── crud.py
│   │   └── database.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── api.js
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── docs/
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Akshayaponikimati/MediMind-AI.git
cd MediMind-AI
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` folder and configure:

```env
GROQ_API_KEY=your_groq_api_key
SECRET_KEY=your_secret_key
```

Replace the placeholder values with your own credentials. Never upload your `.env` file to GitHub.

Start the backend server:

```bash
uvicorn app.main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

Open the frontend URL in your browser to use the application.

## 🔗 Main API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/register` | Register a new user |
| POST | `/users/login` | Authenticate a user |
| POST | `/medicines/` | Add a medicine |
| GET | `/medicines/` | View medicines |
| GET | `/medicines/{id}` | View a medicine |
| PUT | `/medicines/{id}` | Update a medicine |
| DELETE | `/medicines/{id}` | Delete a medicine |
| GET | `/history/` | View reminder history |
| POST | `/chatbot/` | Ask the AI medicine chatbot |

Protected endpoints require a valid JWT access token.

## 🤖 AI Integration

MediMind-AI integrates the Groq API to provide a medicine-related chatbot.

The chatbot is designed to:
- Answer general medicine-related questions.
- Provide basic educational information.
- Encourage users to consult qualified healthcare professionals.

**Disclaimer:** The chatbot is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional before making medication decisions.

## 🔔 Voice Reminder System

The backend uses APScheduler to check scheduled medicine reminders. When a reminder is triggered, the application uses pyttsx3 to speak the reminder and records the event in reminder history.

Voice output is generated on the machine running the backend application.

## 🚀 Future Enhancements

- Family member access and medicine monitoring.
- Improved notification options.
- More advanced AI-powered medicine information.
- Enhanced dashboard and analytics.
- Deployment to a cloud platform.

## 👩‍💻 Developer

**Akshaya Ponikimati**

B.Tech – Computer Science and Engineering

## 📄 License

This project was developed for educational and academic purposes.

## 📸 Application Screenshots

### 1. Login Page
![Login Page](docs/screenshots/login.png)

### 2. Dashboard
![Dashboard](docs/screenshots/dashboard.png)

### 3. Medicine Management
![Medicine Management](docs/screenshots/medicine-management.png)

### 4. Reminder History
![Reminder History](docs/screenshots/reminder-history.png)

### 5. AI Medicine Chatbot
![AI Medicine Chatbot](docs/screenshots/ai-chatbot.png)
