# Intelligent Resume Screening System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-FastAPI-green)](https://fastapi.tiangolo.com/)

**A state-of-the-art, AI-powered platform designed to revolutionize the recruitment process by providing deep, intelligent analysis of resumes against job descriptions.**

This isn't just a keyword matcher. This system leverages advanced NLP and machine learning pipelines to understand context, extract critical qualifications, and provide recruiters with an actionable, data-driven summary in seconds.
---

## The Problem

In today's competitive market, recruiters are inundated with hundreds of resumes for a single role. Manually screening these documents is time-consuming, prone to human error, and often leads to qualified candidates being overlooked. Traditional screening software relies on outdated keyword matching, failing to understand the true context and potential of a candidate.

## Our Solution

The Intelligent Resume Screening System is a future-proof web application that acts as an AI co-pilot for recruiters. It provides:

-   **⚡ Instant, Deep Analysis:** Go from a pile of resumes to a ranked list of top candidates in minutes.
-   **🎯 High Accuracy:** A massive, encyclopedic knowledge base of over 1,000 skills ensures that no qualification is missed.
-   **📊 Actionable Insights:** A visually rich, downloadable PDF report for every candidate, perfect for sharing with hiring managers.
-   **🧠 True Intelligence:** We go beyond keywords with AI-powered summarization and a critical "knock-out" analysis for years of experience.

---

## Key Features

-   **✨ Aesthetic & Modern UI:** A fully interactive, animated frontend with a professional, multi-column layout.
-   **🧠 Advanced Skill Extraction:** A high-precision, database-driven engine recognizes over 1,000 unique skills, tools, and platforms.
-   **⚖️ Experience "Knock-Out" Filter:** Automatically validates if a candidate meets the minimum years of experience, saving critical time.
-   **✍️ AI-Powered Summarization:** Utilizes a Transformer-based model to generate a concise, human-like summary of the candidate's profile.
-   **📈 Visual PDF Reports:** Dynamically generates a professional PDF summary sheet, complete with a skill-breakdown chart and a clear recommendation.

---

## The Tech Stack

| Category      | Technology                                                                                                                                                                  |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Frontend**  | HTML5, CSS3, JavaScript                                                                                                                                                     |
| **Backend**   | Python, FastAPI                                                                                                                                                             |
| **AI / ML**   | spaCy (for PhraseMatching), Transformers (for Summarization), Matplotlib (for Charts), `python-dateutil` (for Experience Analysis)                                         |
| **PDF Gen**   | FPDF2 with Unicode Font Support                                                                                                                                               |
| **Database**  | A comprehensive, custom-built Python dictionary with **1,000+** skills, tools, and platforms.                                                                                 |

---

## Getting Started

1.  **Clone the repository:**
    ```bash
    git clone [YOUR_GITHUB_REPOSITORY_URL]
    cd intelligent-resume-screener
    ```
2.  **Set up the environment (using Conda):**
    ```bash
    conda create --name resume_screener python=3.10
    conda activate resume_screener
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Download the spaCy NLP model:**
    ```bash
    python -m spacy download en_core_web_lg
    ```
5.  **Run the application:**
    ```bash
    uvicorn app.app:app --reload
    ```
    The application will be available at `http://127.0.0.1:8000`. *Note: The first run will download the summarization model and may take several minutes.*

---

## The Vision: Future Enhancements

This project is built on a scalable foundation. Future work will focus on transforming it into an enterprise-grade SaaS platform:

-   [ ] **Custom NER Model:** Train a model to extract `CERTIFICATIONS`, `DEGREES`, and other structured data.
-   [ ] **Candidate Trajectory Prediction:** Analyze career progression to predict high-growth potential.
-   [ ] **Recruiter Dashboard & Candidate Ranking:** Allow bulk uploads and rank all candidates for a role.
-   [ ] **Asynchronous Processing:** Implement a Celery/Redis task queue for handling large volumes of resumes.
-   [ ] **Cloud Deployment & MLOps:** Migrate to a scalable cloud architecture on AWS/GCP.

---

## License

This project is licensed under Rohesh (Me : ))