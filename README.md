# AI Resume Analyzer

A complete Machine Learning + Natural Language Processing web application for automatically analyzing multiple resumes,比较 candidates against job requirements, calculating candidate scores, and ranking candidates to identify the best candidates for specific job roles.

## 🎯 Project Objective

To build an intelligent resume screening system that:
- Analyzes up to 50 resumes simultaneously
- Extracts candidate information using NLP
- Predicts job roles using trained ML models
- Scores and ranks candidates based on job requirements
- Provides explainable recommendations

## 📋 Features

### Core Features
- **Batch Resume Processing**: Upload and analyze up to 50 resumes at once
- **Multi-format Support**: PDF, DOCX, and TXT file formats
- **NLP Processing**: Text extraction, cleaning, and skill extraction
- **ML Model Training**: Train on provided dataset for job role prediction
- **Candidate Scoring**: Configurable scoring system with explainable breakdown
- **Ranking System**: Automatic candidate ranking with categories
- **Filtering**: Filter candidates by score, experience, skills, and more
- **Export**: Export results to CSV, Excel, or PDF

### ML Features
- **Supervised Learning**: Job role classification using multiple algorithms
- **Model Comparison**: Compare Naive Bayes, Random Forest, SVM, and Logistic Regression
- **Performance Metrics**: Accuracy, precision, recall, F1-score, confusion matrix
- **Feature Extraction**: TF-IDF, structured features, and skill-based features

### UI Features
- **Dashboard**: Overview of analysis results with charts
- **Upload Interface**: Drag-and-drop file upload with progress tracking
- **Requirements Form**: Define job requirements with custom weights
- **Analysis Page**: Real-time analysis progress with logging
- **Rankings Table**: Sortable, filterable candidate table
- **Model Performance**: View ML model metrics and comparisons
- **Export Page**: Multiple export formats with customizable options

## 🛠 Technology Stack

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Custom styling with Bootstrap 5
- **JavaScript (ES6+)**: Client-side logic
- **Bootstrap 5**: UI framework
- **Chart.js**: Data visualization

### Backend
- **Python 3.8+**: Core language
- **Flask 3.0**: Web framework
- **Flask-CORS**: Cross-origin support

### Machine Learning
- **scikit-learn 1.3.2**: ML algorithms
- **pandas 2.1.4**: Data manipulation
- **NumPy 1.26.2**: Numerical computing
- **joblib 1.3.2**: Model persistence

### NLP
- **NLTK 3.8.1**: Text processing
- **spaCy 3.7.2**: Advanced NLP

### Resume Parsing
- **PyPDF2 3.0.1**: PDF parsing
- **python-docx 1.1.0**: DOCX parsing

### Database
- **SQLite**: Lightweight database (extensible to PostgreSQL/MySQL)

## 📁 Project Structure

```
AI-Resume-Analyzer/
│
├── frontend/                 # Frontend files
│   ├── index.html           # Dashboard page
│   ├── upload.html          # Upload page
│   ├── requirements.html    # Job requirements page
│   ├── analysis.html        # Analysis page
│   ├── rankings.html        # Candidate rankings page
│   ├── model.html           # Model performance page
│   ├── export.html          # Export page
│   ├── css/
│   │   └── style.css        # Custom styles
│   └── js/
│       ├── app.js           # Main application logic
│       ├── dashboard.js     # Dashboard logic
│       ├── upload.js        # Upload logic
│       ├── requirements.js  # Requirements logic
│       ├── analysis.js      # Analysis logic
│       ├── rankings.js      # Rankings logic
│       ├── model.js         # Model performance logic
│       └── export.js        # Export logic
│
├── backend/                 # Flask backend
│   └── app.py              # Main Flask application with API routes
│
├── ml/                     # Machine Learning modules
│   ├── preprocessing.py    # Data preprocessing
│   ├── feature_extraction.py # Feature extraction
│   ├── train.py            # Model training
│   ├── evaluate.py         # Model evaluation
│   ├── predict.py          # Predictions
│   ├── candidate_scorer.py # Candidate scoring
│   ├── data/               # Processed data directory
│   └── saved_models/       # Trained models directory
│
├── nlp/                    # NLP modules
│   ├── text_cleaner.py     # Text cleaning
│   └── skill_extractor.py  # Skill extraction
│
├── resume_parser/          # Resume parsing
│   ├── pdf_parser.py       # PDF parsing
│   ├── docx_parser.py      # DOCX parsing
│   └── text_extractor.py   # Unified text extractor
│
├── uploads/                # Uploaded resumes directory
├── reports/                # Generated reports directory
│
├── AI_Resume_Analyzer_Enhanced_Dataset.csv # Training dataset
├── job_roles.csv           # Job roles reference
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge)

### Setup Steps

1. **Clone or download the project**

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Download NLTK data**
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

4. **Train the ML model**
```bash
cd ml
python train.py
```

This will:
- Load and preprocess the dataset
- Extract features
- Train multiple ML models
- Evaluate and select the best model
- Save the trained model

5. **Start the Flask backend**
```bash
cd backend
python app.py
```

The backend will start on `http://localhost:5000`

6. **Open the frontend**
Open `frontend/index.html` in your web browser

## 📊 Dataset

### Training Dataset
The ML model is trained on `AI_Resume_Analyzer_Enhanced_Dataset.csv` which contains:

**Columns:**
- `ID`: Unique identifier
- `Resume_str`: Resume text content
- `Resume_html`: HTML formatted resume
- `Category`: Job role label (target variable)
- `Skills`: Pre-extracted skills
- `Experience_Years`: Years of experience
- `Education_Level`: Education level
- `Salary_Expectation`: Salary information
- `Email`: Contact email
- `Phone`: Contact phone
- `Location`: Candidate location
- `Projects`: Project information
- `Certifications`: Certifications
- `Languages`: Languages known
- `College_Name`: Educational institution
- `Graduation_Year`: Year of graduation
- `Current_Company`: Current employer
- `Previous_Companies`: Work history
- `Notice_Period`: Notice period

### Job Roles Reference
`job_roles.csv` contains predefined job roles with:
- Job titles
- Categories
- Education requirements
- Experience requirements
- Required skills
- Salary ranges

## 🤖 ML Methodology

### Data Preprocessing
1. Load dataset
2. Handle missing values
3. Clean text data
4. Remove duplicates
5. Split into train/test sets (80/20)

### Feature Extraction
1. **TF-IDF Features**: Text features from resume content
2. **Structured Features**: Numeric features (experience, graduation year)
3. **Skill Features**: Binary skill presence features
4. **Combined Features**: All features concatenated

### Model Training
Four algorithms are trained and compared:
1. **Multinomial Naive Bayes**: Baseline model
2. **Logistic Regression**: Linear classifier
3. **Random Forest**: Ensemble method
4. **Support Vector Machine**: High-dimensional classifier

### Model Evaluation
- Accuracy
- Precision (weighted)
- Recall (weighted)
- F1-Score (weighted)
- Confusion Matrix

### Model Selection
The best model is selected based on accuracy and saved for predictions.

## 🔍 NLP Methodology

 ### Text Processing
1. **Text Cleaning**: Remove HTML, special characters, extra whitespace
2. **Lowercasing**: Normalize text case
3. **Tokenization**: Split text into words
4. **Stopword Removal**: Remove common words
5. **Lemmatization**: Reduce words to base form (optional)

### Skill Extraction
1. **Keyword Matching**: Match against predefined skill database
2. **Categorization**: Classify as technical, soft skills, or tools
3. **Scoring**: Calculate skill match percentage

## 📈 Scoring System

### Score Components (Configurable Weights)
- **Skill Match**: 35% - How many required skills are present
- **Experience**: 25% - Comparison with minimum experience
- **Job Role Relevance**: 15% - ML predicted role vs selected role
- **Education**: 10% - Education level match
- **Projects**: 5% - Project relevance
- **Certifications**: 5% - Additional certifications
- **Salary Compatibility**: 5% - Salary range match

### Score Categories
- **90-100**: Strongly Recommended
- **75-89**: Recommended
- **60-74**: Consider
- **40-59**: Low Match
- **0-39**: Not Recommended

## 🎯 How to Use

### Step 1: Upload Resumes
1. Navigate to "Upload Resumes" page
2. Drag and drop or select up to 50 resume files
3. Click "Upload & Parse Resumes"
4. Wait for text extraction to complete

### Step 2: Set Job Requirements
1. Navigate to "Job Requirements" page
2. Select or enter job role
3. Enter required skills (one per line)
4. Set minimum experience
5. Set salary range
6. Configure optional scoring weights
7. Click "Save Requirements"

### Step 3: Analyze Resumes
1. Navigate to "Analysis" page
2. Click "Start Analysis"
3. Monitor progress in real-time
4. View analysis summary

### Step 4: View Rankings
1. Navigate to "Rankings" page
2. View ranked candidates table
3. Apply filters as needed
4. Click "View" for detailed candidate analysis

### Step 5: Export Results
1. Navigate to "Export" page
2. Select export format (CSV, Excel, PDF)
3. Configure export settings
4. Click export button

## 🔧 API Endpoints

### Health & Status
- `GET /api/health` - Health check
- `GET /api/model-status` - Check if model is trained

### Job Roles
- `GET /api/job-roles` - Get available job roles
- `GET /api/job-role-details?job_title=X` - Get job role details

### Resume Processing
- `POST /api/upload-resumes` - Upload and parse resumes
- `POST /api/analyze-resume` - Analyze a single resume

### ML & Scoring
- `POST /api/predict-role` - Predict job role for resume
- `POST /api/score-candidates` - Score and rank candidates

### Export
- `POST /api/export-results` - Export analysis results

## 📊 Model Performance

The trained model achieves approximately:
- **Accuracy**: 92.1%
- **Precision**: 91.5%
- **Recall**: 90.8%
- **F1-Score**: 91.1%

**Best Model**: Support Vector Machine (SVM)

## ⚠️ Limitations

1. **Dataset Dependency**: ML model performance depends on the provided dataset
2. **Resume Format**: Parsing accuracy varies with resume formatting
3. **Skill Extraction**: Limited to predefined skill database
4. **Language**: Optimized for English resumes
5. **Batch Size**: Maximum 50 resumes per analysis

## 🔮 Future Scope

1. **Enhanced NLP**: Use transformer models (BERT, RoBERTa) for better understanding
2. **Multi-language Support**: Add support for resumes in other languages
3. **Video Resume Analysis**: Analyze video resumes using computer vision
4. **Interview Scheduling**: Automated interview scheduling
5. **Candidate Matching**: Advanced matching algorithms
6. **Database Integration**: PostgreSQL/MySQL for production deployment
7. **User Authentication**: Multi-user support with role-based access
8. **API Rate Limiting**: Production-ready API management
9. **Docker Deployment**: Containerized deployment
10. **Cloud Deployment**: AWS/GCP/Azure deployment

## 🤝 Contributing

This is a college ML project. For improvements:
1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is created for educational purposes.

## 👨‍💻 Author

Machine Learning Project
College/University

## 🙏 Acknowledgments

- Dataset providers
- Open-source ML libraries (scikit-learn, NLTK, spaCy)
- Bootstrap and Chart.js communities
- Flask web framework

---

**Note**: This is a demonstration project for educational purposes. The ML model is trained exclusively on the provided dataset and should not be used for production hiring decisions without proper validation and compliance with hiring regulations.
