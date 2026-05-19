# ATS Resume Scanner

A Flask-based ATS (Applicant Tracking System) resume scanner that extracts text from uploaded PDF resumes and scores them against a job description using TF-IDF vectorization and cosine similarity.

**Live Demo:** https://ats-scanner-u7s4.onrender.com

## Features

- Upload resume as PDF — text extracted automatically using pdfplumber
- Paste any job description
- Get an ATS match score (%)
- See matched and missing keywords instantly

## Tech Stack

- **Backend:** Python, Flask, pdfplumber, scikit-learn
- **ML:** TF-IDF Vectorization, Cosine Similarity
- **Frontend:** HTML, CSS, Vanilla JS
- **Deployment:** Render

## Project Structure

ats-scanner/
├── app.py          # Flask routes and API endpoints
├── scanner.py      # ATSScanner class — NLP logic
├── requirements.txt
└── templates/
    └── index.html  # Frontend UI

## How It Works

1. User uploads a PDF resume and pastes a job description
2. Flask receives the PDF via request.files (multipart/form-data)
3. pdfplumber extracts raw text from the PDF
4. ATSScanner vectorizes both texts using TF-IDF
5. Cosine similarity score is calculated between resume and JD
6. Matched and missing keywords are returned as JSON

## Run Locally

git clone https://github.com/VanshPatawari0605/ats-scanner.git
cd ats-scanner
pip install -r requirements.txt
python app.py

Open http://127.0.0.1:5000 in your browser.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | /        | Serves the frontend UI |
| POST   | /scan    | Scan plain text resume vs JD |
| POST   | /scan-pdf | Upload PDF resume and scan vs JD |

## Author

Vansh Patawari — GitHub: https://github.com/VanshPatawari0605 · LinkedIn: https://linkedin.com/in/vansh-patawari-8ab0432a8
