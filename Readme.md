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
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│ ├── raw/ # your collected texts (optional)
│ ├── labeled_samples.csv # text + category (for training)
│ └── demo_inputs.txt # 5-10 demo notices
│
├── artifacts/ # saved model/vectorizer after training
│ ├── vectorizer.pkl
│ └── classifier.pkl
│
├── src/
│ ├── app.py # main entry
│ │
│ ├── controllers/
│ │ ├── train_controller.py # trains model
│ │ └── analyze_controller.py # runs full pipeline on input text
│ │
│ ├── models/
│ │ ├── category_classifier.py # ML model wrapper
│ │ └── priority_scorer.py # priority logic
│ │
│ ├── extractors/
│ │ ├── base_extractor.py # interface
│ │ ├── common_extractor.py # date/time/location + keylines + summary
│ │ ├── exam_extractor.py
│ │ ├── routine_extractor.py
│ │ ├── scholarship_extractor.py
│ │ ├── job_extractor.py
│ │ └── seminar_extractor.py
│ │
│ ├── schemas/
│ │ └── schemas.py # Python dict schemas per category
│ │
│ ├── utils/
│ │ ├── text_cleaner.py # normalize Bangla/English, whitespace
│ │ ├── regex_bank.py # all regex patterns in one place
│ │ ├── sentence_splitter.py
│ │ └── metrics.py # evaluation helpers
│ │
│ └── views/
│ ├── cli_view.py # prints nicely
│ └── json_view.py # structured JSON output
│
└── tests/ # optional later

Design principles:

- MVC architecture
- OOP-based extractors
- Schema-first extraction
- Clean separation of concerns
