# Health Prediction App

## Project Overview

Health Prediction App is a full-stack web application that allows users to manage patient health records and generate AI-powered health predictions using Google Gemini AI.

Users can:

* Add patient records
* View patient records
* Edit patient information
* Delete patient records
* Generate AI-based health remarks using blood test values

---

## Tech Stack

### Frontend

* React.js
* Vite
* Bootstrap

### Backend

* Python Flask
* Flask-CORS

### Database

* SQLite

### AI Integration

* Google Gemini API

---

## Features

### Patient Management

* Add Patient
* View Patient Records
* Edit Patient
* Delete Patient

### Validation

* Email Validation
* Future DOB Restriction
* Positive Blood Value Validation

### AI Features

* Gemini AI Health Prediction
* Automatic Remarks Generation
* AI Remarks Stored in Database

### Database

* SQLite Persistent Storage

---

## Installation

### Clone Repository

git clone https://github.com/Neha-004/health-prediction-app.git

cd health-prediction-app

---

## Backend Setup

cd backend

pip install -r requirements.txt

python app.py

Backend URL:

http://localhost:5000

---

## Frontend Setup

cd frontend

npm install

npm run dev

Frontend URL:

http://localhost:5173

---

## Environment Variables

Create:

backend/.env

Example:

GEMINI_API_KEY=YOUR_API_KEY

SECRET_KEY=YOUR_SECRET_KEY

DB_PATH=health_app.db

---

## API Endpoints

### Get All Patients

GET /patients

### Add Patient

POST /patients

### Update Patient

PUT /patients/<id>

### Delete Patient

DELETE /patients/<id>

---

## Screenshots

### Home Page

(Add Screenshot Here)

### Patient Records

(Add Screenshot Here)

### AI Generated Remarks

(Add Screenshot Here)

---

## Author

Neha Tomar

GitHub:
https://github.com/Neha-004

LinkedIn:
(Add LinkedIn URL)

---

## License

This project is created for educational and assignment purposes.
