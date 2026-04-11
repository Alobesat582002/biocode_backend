# 🏥 BIO CODE - Backend System 🧬

> **An Intelligent Daily Health Monitoring System for Chronic Disease Patients.**
> This repository contains the Backend API and background services for the BIO CODE platform.

## 🌟 Overview
BIO CODE is a comprehensive digital healthcare platform designed to bridge the gap between chronic disease patients and healthcare providers. It offers an end-to-end medical journey, starting from AI-driven symptom analysis, intelligent doctor recommendations, seamless appointment booking, and automated medication reminders.

## 🚀 Key Features
* **🔐 Advanced Authentication:** Secure login/registration with JWT tokens and OTP-based password recovery.
* **🤖 AI Medical Triage (Gemini API):** An intelligent medical chatbot and symptom analyzer that directs patients to the right specialization.
* **📍 Smart Doctor Recommendation (KNN):** A K-Nearest Neighbors machine learning algorithm that recommends the best doctors based on distance, specialization, and chronic disease type.
* **📅 Appointments Management:** Real-time booking system allowing doctors to approve, reject, or modify appointments.
* **📋 Digital Medical Logs:** Secure, nested JSON records mapping patients' diagnoses, symptoms, and prescribed medications.
* **⏰ Smart Calendar & Reminders:** Automated email notifications for medication doses and medical tests, powered by Celery and Redis.
* **🌐 Community Blog:** A platform for patients to share experiences and rate doctors securely.
* **📊 Doctor Dashboard:** Statistical insights and analytics for healthcare providers.

## 🛠️ Tech Stack & Architecture
* **Framework:** Python 3.x / Django & Django REST Framework (DRF)
* **Database:** MySQL
* **Background Jobs:** Celery & Redis (Message Broker)
* **AI Integration:** Google Gemini API & Scikit-Learn (ML)
* **Cloud Storage:** Cloudinary (for profile pictures and medical attachments)
* **Architecture:** Repository Pattern & Services Layer (Clean Architecture & SOLID principles)

## ⚙️ Local Development Setup

### 1. Prerequisites
* Python (3.10+)
* MySQL Server
* Redis Server (Running on port `6379`)

### 2. Installation Steps
Clone the repository and navigate to the backend folder:
```bash
git clone [https://github.com/your-username/biocode-backend.git](https://github.com/your-username/biocode-backend.git)
cd biocode-backend