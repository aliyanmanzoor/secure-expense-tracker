# Secure Expense Tracker (CLI)

## 📌 Project Overview
Secure Expense Tracker is a **Python-based command-line application** designed to help users securely record, manage, and analyze daily expenses.  
The project focuses on **security, data handling, and basic analytical thinking**, making it suitable for internship-level evaluation.

---

## 🎯 Objectives
- Practice secure software design principles
- Apply database handling using SQLite
- Implement authentication with hashed passwords
- Perform expense analysis and anomaly detection
- Build a clean, modular Python project

---

## ✨ Features
- User registration and login with **secure password hashing**
- Add, view, and store expenses (date, category, amount, description)
- Monthly and category-wise expense summaries
- **Anomaly detection** to flag unusually high expenses using simple statistical methods
- Fully terminal-based (CLI) application

---

## 🛠️ Technologies Used
- **Python**
- **SQLite**
- Object-Oriented Programming (OOP)
- Basic security concepts (hashing, validation)
- Simple data analysis / anomaly detection

---

## 📂 Project Structure
secure_expense_tracker/
├─ main.py # CLI entry point
├─ auth.py # user registration & login
├─ expense.py # expense data model
├─ database.py # SQLite database handling
├─ analytics.py # expense summaries & reports
├─ anomaly_detection.py # anomaly detection logic
├─ utils.py # helper functions
├─ data/ # database files
└─ README.md

---

## ▶️ How to Run
1. Clone the repository
2. Navigate to the project folder
3. Run the application:


python main.py
Follow the on-screen terminal menu

🔐 Security Notes
1. Passwords are never stored in plain text
2. Secure hashing is used for authentication
3. Input validation is applied to reduce invalid or malicious data

📊 Anomaly Detection
The application includes a basic anomaly detection module that identifies unusually high expenses using simple statistical techniques (e.g., thresholds or Z-score–based logic).
This demonstrates the application of introductory machine learning concepts.

🚀 Future Improvements
1. Add report export (CSV / PDF)
2. Add GUI or web interface
3. Improve anomaly detection with advanced ML models
4. Multi-user role management
