# Smart Document Assistant 🧠📄

A Machine Learning–powered document understanding system that classifies academic and job-related documents and extracts **category-specific structured information** automatically.

This project is designed with real-life Bangladeshi student use cases in mind (exam notices, job circulars, scholarships, routines, seminars).

---

## 🚀 Features

### 1️⃣ Document Classification (ML)

Automatically classifies input text into categories such as:

- Exam Notice
- Job Circular
- Routine
- Scholarship / Admission
- Seminar / Meeting
- Other

Uses:

- TF-IDF
- Linear SVM (scikit-learn)

---

### 2️⃣ Common Information Extraction

Extracted for **all documents**:

- Dates
- Times
- Location / Venue
- Priority (Urgent / Soon / Normal)
- Important key lines (top 3–5)
- Short summary

---

### 3️⃣ Category-Specific Extraction (Schema-based)

#### 📘 Exam Notice

- Course code
- Course title
- Exam type (midterm / final / quiz)
- Topics / syllabus
- Batch
- Venue
- Instructions

#### 💼 Job Circular

- Company name
- Position(s)
- Experience requirement
- Deadline
- Location
- Required skills
- Salary range (if available)

Each category has its **own schema**, ensuring relevant fields only.

---

## 🧱 Project Architecture

smart_doc_assistant/
├── data/
│ └── labeled_samples.csv
├── artifacts/
│ └── classifier.pkl
├── src/
│ ├── app.py
│ ├── controllers/
│ ├── models/
│ ├── extractors/
│ ├── schemas/
│ ├── utils/
│ └── views/
├── tests/
├── requirements.txt
└── README.md

Design principles:

- MVC architecture
- OOP-based extractors
- Schema-first extraction
- Clean separation of concerns
