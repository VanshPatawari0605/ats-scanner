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
