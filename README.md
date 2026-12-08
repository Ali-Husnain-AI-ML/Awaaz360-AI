# Awaaz360 AI 🇵🇰

### Multilingual Citizen Feedback & Complaint Intelligence System

Awaaz360 AI is an AI-powered citizen feedback analysis platform designed
to help understand and classify public complaints in **English, Urdu,
and Roman Urdu**.

The system analyzes citizen feedback, predicts complaint categories and
sentiment, assigns priority levels, and suggests the relevant government
department.

## Key Features

-   **Multilingual Analysis:** Supports English, Urdu, and Roman Urdu.
-   **Complaint Classification:** Classifies feedback into 8 service
    categories.
-   **Sentiment Analysis:** Identifies Positive, Negative, and Neutral
    sentiment.
-   **Priority Assessment:** Assigns Low, Medium, High, or Urgent
    priority using rule-based logic.
-   **Department Recommendation:** Suggests the relevant department.
-   **Dashboard:** Displays feedback statistics and analysis results.
-   **Dataset Explorer:** Explore available feedback records.
-   **Live Submissions:** Save, view, and manage submitted feedback.
-   **REST API:** Backend powered by FastAPI.

## Supported Languages

1.  English
2.  Urdu
3.  Roman Urdu

## Complaint Categories

1.  Roads & Infrastructure
2.  Water Supply
3.  Electricity
4.  Sanitation
5.  Healthcare
6.  Education
7.  Traffic
8.  General Complaints

## Technology Stack

  Component           Technologies
  ------------------- ------------------------------
  Frontend            React, Vite, Bootstrap
  Backend             Python, FastAPI
  Machine Learning    Scikit-learn, TF-IDF
  NLP                 Multilingual text processing
  Data Processing     Pandas, NumPy
  Model Storage       Joblib
  API Communication   REST API, Axios

## Machine Learning Models

Awaaz360 AI uses trained machine learning models for:

-   Complaint category prediction
-   Sentiment classification

Expected model files:

-   `outputs/category_model/category_model.joblib`
-   `outputs/sentiment_model/sentiment_model.joblib`

**Priority assessment:** Currently implemented using keyword-based rules
rather than a trained priority prediction model.

### Model Evaluation

An experimental multilingual sentiment benchmark using a synthetic
dataset reported:

-   XLM-R Accuracy: 0.83
-   Macro F1-score: 0.83

These results are preliminary synthetic-data benchmark results and
should not be interpreted as real-world performance.

## Project Structure

``` text
Awaaz360-AI/
├── api.py
├── README.md
├── requirements.txt
├── data/
│   └── processed/
├── outputs/
│   ├── category_model/
│   └── sentiment_model/
├── scripts/
└── frontend/
    ├── src/
    ├── package.json
    └── index.html
```

## Installation & Setup

### 1. Clone the Repository

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Awaaz360-AI
```

### 2. Create and Activate Virtual Environment

``` bash
python -m venv venv
```

Windows PowerShell:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

``` bash
pip install -r requirements.txt
```

### 4. Start the Backend

``` bash
python -m uvicorn api:app --reload --host 127.0.0.1 --port 8000
```

Backend: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 5. Start the Frontend

Open another terminal:

``` bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`

## API Endpoints

  Method   Endpoint                            Description
  -------- ----------------------------------- ---------------------------
  GET      `/api/health`                       Backend health check
  GET      `/api/stats`                        Dashboard statistics
  GET      `/api/dataset`                      Retrieve dataset records
  POST     `/api/analyze`                      Analyze citizen feedback
  GET      `/api/submissions`                  Retrieve live submissions
  DELETE   `/api/submissions`                  Clear submission history
  DELETE   `/api/submissions/{record_index}`   Delete a submission

## Example Feedback

**English:**\
"There has been no water supply in our area for three days."

**Urdu:**\
"ہمارے علاقے میں گزشتہ تین دن سے پانی نہیں آ رہا۔"

**Roman Urdu:**\
"Hamare ilaqay mein teen din se pani nahi aa raha."

The system analyzes submitted feedback and returns the predicted
category, sentiment, priority, confidence scores, and suggested
department.

## Dataset Information

The initial balanced dataset contains 360 synthetic feedback records:

-   English: 120
-   Urdu: 120
-   Roman Urdu: 120

The dataset is intended for development and experimentation. It does not
represent verified real-world citizen complaints.

## Security & Data Notes

-   Do not commit virtual environments or `node_modules`.
-   Do not upload private credentials or API keys.
-   Do not commit live citizen submission records.
-   Keep sensitive or personal information out of public datasets.

## Project Purpose

Awaaz360 AI demonstrates how multilingual Natural Language Processing
and machine learning can support the analysis of citizen feedback and
improve understanding of public service complaints.

------------------------------------------------------------------------

**Developed as an AI/ML project under the PITB internship program.**
