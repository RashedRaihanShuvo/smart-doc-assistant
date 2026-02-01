# Smart Document Assistant

A Machine Learning–powered document understanding system that classifies academic and job-related documents and extracts **category-specific structured information** automatically.

This project is designed with real-life Bangladeshi student use cases in mind (exam notices, job circulars, scholarships, routines, seminars).


### Document Classification (ML)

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

### Common Information Extraction

Extracted for **all documents**:
- Dates
- Times
- Location / Venue
- Priority (Urgent / Soon / Normal)
- Important key lines (top 3–5)
- Short summary

---

### Category-Specific Extraction (Schema-based)

#### Exam Notice
- Course code  
- Course title  
- Exam type (Midterm / Final / Quiz / Viva)  
- Topics / syllabus  
- Batch  
- Venue  
- Instructions  

#### Job Circular
- Company name  
- Position(s)  
- Experience requirement  
- Application deadline  
- Location  
- Required skills / qualifications  
- Salary range (if available)  

#### Class Routine
- Effective date  
- Day-wise schedule entries  
- Time slot  
- Course code  
- Room / venue  

#### Scholarship / Admission
- Application deadline  
- Eligibility criteria (CGPA, department, etc.)  
- Required documents  
- Application link (if available)  

#### Seminar / Meeting
- Title  
- Speaker / guest  
- Date & time  
- Venue / location  
- Registration link (if available)  

#### Other / Unknown
- General summary  
- Important key lines  
- Date & time (if detected)  
- Priority level 

Each category has its **own schema**, ensuring relevant fields only.

---

## Project Structure

```text
smart_doc_assistant/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                    # collected raw texts (optional)
│   ├── labeled_samples.csv     # text + category (training data)
│   └── demo_inputs.txt         # 5–10 demo notices
├── artifacts/
│   ├── vectorizer.pkl          # saved TF-IDF vectorizer
│   └── classifier.pkl          # trained ML model
├── src/
│   ├── app.py                  # main entry point
│   ├── controllers/
│   │   ├── train_controller.py     # model training logic
│   │   └── analyze_controller.py   # full pipeline execution
│   ├── models/
│   │   ├── category_classifier.py  # ML classifier wrapper
│   │   └── priority_scorer.py      # priority detection logic
│   ├── extractors/
│   │   ├── base_extractor.py       # extractor interface
│   │   ├── common_extractor.py     # date/time/location/summary
│   │   ├── exam_extractor.py       # exam notice extraction
│   │   ├── job_extractor.py        # job circular extraction
│   │   ├── routine_extractor.py    # class routine extraction
│   │   ├── scholarship_extractor.py# scholarship/admission extraction
│   │   └── seminar_extractor.py    # seminar/meeting extraction
│   ├── schemas/
│   │   └── schemas.py              # schemas per document category
│   ├── utils/
│   │   ├── text_cleaner.py         # text normalization
│   │   ├── regex_bank.py           # centralized regex patterns
│   │   └── sentence_splitter.py    # sentence segmentation
│   ├── views/
│   │   ├── cli_view.py             # CLI formatted output
│   │   └── json_view.py            # structured JSON output
├── tests/                           # optional (future)
```

---

### Design principles:

- MVC architecture
- OOP-based extractors
- Schema-first extraction
- Clean separation of concerns

## Tech Stack
- Python  
- scikit-learn  
- pandas, numpy  
- TF-IDF + Linear SVM  
- Regex-based NLP  
- VS Code + Virtual Environment  

---

## ⚙️ Setup Instructions

#### 1. Clone the Repository
```bash
git clone https://github.com/RashedRaihanShuvo/smart-doc-assistant
cd smart-doc-assistant
```

#### 2. Create Virtual Environment
```bash
python -m venv .venv
```
Activate:(Windows)
```bash
.venv\Scripts\activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Train the Classifier
```bash
python src/app.py train
```

The trained model is saved to:
artifacts/classifier.pkl

#### 5. Run the Application
```bash
python src/app.py
```
Paste document text and press Enter on an empty line.

#### Example 

##### Input
> Final Exam for CSE101 will be held on Jan 10 at 9 AM in Room 402.
>

##### Output
```json
{
  "category": "Exam Notice",
  "course_code": "CSE101",
  "date": "Jan 10",
  "time": "9 AM",
  "venue": "Room 402"
}
```

---

### Future Improvements
 - PDF document input support
 - Enhanced Bangla NLP processing
 - Confidence scoring for predictions
 - Web interface (Flask)
 - Active learning for dataset expansion