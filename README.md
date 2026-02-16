HealthMate – AI Powered Symptom & Risk Analyzer

An intelligent healthcare web application that analyzes user symptoms and predicts possible health risks using Machine Learning.

🚀 Overview

HealthMate is an AI-powered web application designed to assist users in understanding potential health conditions based on their symptoms.

It leverages Machine Learning models to:

Analyze symptoms

Predict possible diseases

Estimate risk levels

Provide basic health guidance

⚠️ This system is for educational and informational purposes only. It is not a substitute for professional medical advice.

🎯 Features

✅ Symptom-based disease prediction
✅ Risk level analysis (Low / Medium / High)
✅ User authentication (Login/Register)
✅ Role-based system (Admin & User)
✅ Medical history tracking
✅ Interactive dashboard
✅ Clean and responsive UI
✅ REST API integration

🧠 AI / Machine Learning

The application uses:

Supervised Machine Learning algorithms

Symptom-to-disease classification model

Data preprocessing & feature encoding

Probability-based risk scoring

ML Workflow

Data Collection

Data Cleaning

Feature Engineering

Model Training

Model Evaluation

Deployment

🏗️ Tech Stack
Frontend

React.js

Tailwind CSS / Bootstrap

Axios

React Router

Backend

Node.js

Express.js

REST APIs

JWT Authentication

Database

MongoDB

Machine Learning

Python

Scikit-learn

Pandas

NumPy

📂 Project Structure
HealthMate/
│
├── backend/
│   ├── controllers/
│   ├── models/
│   ├── routes/
│   ├── middleware/
│   └── server.js
│
├── frontend/
│   ├── components/
│   ├── pages/
│   ├── services/
│   └── App.js
│
├── ml-model/
│   ├── model_training.ipynb
│   ├── model.pkl
│   └── preprocessing.py
│
└── README.md

🔐 Authentication Flow

User Registration

Password hashing (bcrypt)

JWT token generation

Protected routes

Role-based authorization

📊 How It Works

User enters symptoms

Backend sends data to ML model

Model predicts possible disease

Risk level calculated

Results displayed with recommendations

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/yourusername/HealthMate.git
cd HealthMate

2️⃣ Backend Setup
cd backend
npm install
npm start

3️⃣ Frontend Setup
cd frontend
npm install
npm start

4️⃣ ML Model Setup
cd ml-model
pip install -r requirements.txt
python app.py

🌍 Environment Variables

Create a .env file in backend:

PORT=5000
MONGO_URI=your_mongodb_connection
JWT_SECRET=your_secret_key

📈 Future Enhancements

AI chatbot for health queries

Integration with wearable devices

Real-time health monitoring

Multi-language support

Doctor consultation booking

Mobile application version

🎓 Use Case

Educational healthcare demo project

AI-based predictive system

Final year project

Resume / Portfolio showcase

HealthTech startup prototype

📌 Screenshots

(Add screenshots of dashboard, prediction page, login page here)

🤝 Contributing

Contributions are welcome!
Feel free to fork this repository and submit a pull request.

📄 License

This project is licensed under the MIT License.

👨‍💻 Author

Shivam Pal
Full Stack Developer | AI Enthusiast
