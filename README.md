<div align="center">
  <br />
    <img src="https://img.icons8.com/color/124/api-settings.png" alt="BioCode Backend Logo" width="80" />
  <br />

  # ⚙️ BioCode - Intelligent Backend Engine

  **The AI-Powered Core of the BioCode Healthcare Ecosystem.**  
  *A high-performance, ML-integrated RESTful API built to process medical data safely, smartly, and swiftly.*

  ---

  [![Django](https://img.shields.io/badge/Django-5.x-092E20.svg?style=for-the-badge&logo=django)](https://www.djangoproject.com/)
  [![Django Rest Framework](https://img.shields.io/badge/DRF-3.x-red.svg?style=for-the-badge&logo=django)](https://www.django-rest-framework.org/)
  [![Python](https://img.shields.io/badge/Python-3.10+-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
  [![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1.svg?style=for-the-badge&logo=mysql)](https://www.mysql.com/)

</div>

<br />

## 🌟 Architecture Overview
The BioCode backend is engineered using **Layered / Clean Architecture**, separating the API endpoints (Views) from the business logic (Services/Use Cases). This ensures massive scalability and prevents business rules from being tightly coupled to the framework. 

It powers the BioCode Frontend by providing endpoints for Machine Learning recommendations, JWT-based security, live chat algorithms, and massive media uploads through Cloudinary.

## 🔥 Core Capabilities

### 🧠 Artificial Intelligence Integration
- **Gemini NLP Engine:** Processes raw text from patients describing their symptoms, and uses advanced NLP to detect the required medical specialty.
- **K-Nearest Neighbors (KNN):** A custom Python ML service that calculates the Haversine distance globally between the patient's GPS coordinates and doctor clinics, mapping the best doctors nearby.

### 🛡️ Iron-Clad Security
- **JWT Pipelines:** Stateless secure authentication using JSON Web Tokens (Refresh & Access handlers).
- **Graceful File Handling:** Built-in safeguards preventing backend crashes (`BufferedRandom` deepcopy prevention) when users upload files larger than 2.5MB. All media is safely encrypted and routed to Cloudinary.

### 🩺 Advanced Medical Processing
- **Booking Matrix:** Algorithmic time-slot overlap prevention. Doctors seamlessly accept/reject appointments with automated status cascades.
- **Dynamic Rating System:** Live DB aggregation that fetches, dynamically calculates averages (`Avg`), and counts (`Count`) reviews on-the-fly for real-time doctor rating reliability.
- **Biomedical Entity Relationships:** Complex relational mapping bridging `Users`, `PatientProfiles`, `DoctorProfiles`, and `MedicalLogs`.

<br />

## 🛠️ Stack Specifications

- **Engine:** Python 3.x
- **Framework:** Django & Django REST Framework (DRF)
- **Database:** MySQL / SQLite
- **AI Triage:** Scikit-Learn `math` patterns & Google Gemini LLM
- **Cloud Storage:** Cloudinary API
- **Tooling:** CORS Headers, DRF SimpleJWT

<br />

## ⚙️ Local Development Setup

### 1. Prerequisites
Ensure you have Python 3.10+ installed on your machine.

### 2. Clone and Setup Environment
```bash
git clone https://github.com/YOUR_USERNAME/biocode_backend.git
cd biocode_backend

# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
# Or (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Variables (`.env`)
Create a `.env` file in the root directory (Next to `manage.py`) containing your credentials:
```env
SECRET_KEY=your-django-secure-key
DEBUG=True

# Cloudinary Integration
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret

# AI Integration
GEMINI_API_KEY=your_gemini_key
```

### 5. Database Setup & Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Run the Engine!
```bash
python manage.py runserver
```
Your intelligent API is now listening at `http://127.0.0.1:8000`. 🚀

<br />

---
<div align="center">
  <sub>Engineered with precision for Next-Gen Healthcare</sub>
</div>