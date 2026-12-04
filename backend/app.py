"""
Flask Backend for AI Resume Analyzer
Main application file with API routes
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import pandas as pd
import json
from werkzeug.utils import secure_filename
import traceback

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ml.predict import ResumePredictor
from ml.candidate_scorer import CandidateScorer
from resume_parser.text_extractor import TextExtractor
from resume_parser.split_pdf_resumes import PDFResumeSplitter
from nlp.skill_extractor import SkillExtractor
from nlp.text_cleaner import TextCleaner

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt'}
MAX_FILES = 50

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize components
predictor = None
scorer = None
text_extractor = None
pdf_splitter = None
skill_extractor = None
text_cleaner = None

def initialize_components():
    """Initialize ML and NLP components"""
    global predictor, scorer, text_extractor, pdf_splitter, skill_extractor, text_cleaner
    
    try:
        print("Initializing ML components...")
        predictor = ResumePredictor()
        scorer = CandidateScorer()
        text_extractor = TextExtractor()
        pdf_splitter = PDFResumeSplitter()
        skill_extractor = SkillExtractor()
        text_cleaner = TextCleaner()
        print("Components initialized successfully")
    except Exception as e:
        print(f"Error initializing components: {str(e)}")
        print("ML components may not be available until model is trained")


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# API Routes

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'components_loaded': predictor is not None
    })


@app.route('/api/job-roles', methods=['GET'])
def get_job_roles():
    """Get available job roles from dataset"""
    try:
        job_roles_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dataset/job_roles.csv')
        job_roles_df = pd.read_csv(job_roles_path)
        roles = job_roles_df['Job Title'].unique().tolist()
        categories = job_roles_df['Category'].unique().tolist()
        
        return jsonify({
            'success': True,
            'roles': roles,
            'categories': categories
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/job-role-details', methods=['GET'])
def get_job_role_details():
    """Get details for a specific job role"""
    try:
        job_title = request.args.get('job_title')
        if not job_title:
            return jsonify({'success': False, 'error': 'job_title parameter required'}), 400
        
        job_roles_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dataset/job_roles.csv')
        job_roles_df = pd.read_csv(job_roles_path)
        role_data = job_roles_df[job_roles_df['Job Title'] == job_title]
        
        if role_data.empty:
            return jsonify({'success': False, 'error': 'Job role not found'}), 404
        
        role_dict = role_data.iloc[0].to_dict()
        
        return jsonify({
            'success': True,
            'data': role_dict
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/upload-resumes', methods=['POST'])
def upload_resumes():
    """Upload and parse resume files"""
    try:
        if 'files' not in request.files:
            return jsonify({'success': False, 'error': 'No files provided'}), 400
        
        files = request.files.getlist('files')
        
        if len(files) > MAX_FILES:
            return jsonify({
                'success': False,
                'error': f'Maximum {MAX_FILES} resumes allowed'
            }), 400
        
        if len(files) == 0:
            return jsonify({'success': False, 'error': 'No files selected'}), 400
        
        parsed_resumes = []
        errors = []
        
        for i, file in enumerate(files):
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Check if it's a combined PDF (based on filename or number of pages)
                is_combined_pdf = request.form.get('combined_pdf', 'false').lower() == 'true'
                
                if filename.endswith('.pdf') and is_combined_pdf:
                    # Split combined PDF into individual resumes
                    split_method = request.form.get('split_method', 'page')
                    
                    if split_method == 'page':
                        resumes = pdf_splitter.split_by_page(filepath)
                    elif split_method == 'keywords':
                        resumes = pdf_splitter.split_by_keywords(filepath)
                    else:
                        resumes = pdf_splitter.split_by_page_breaks(filepath)
                    
                    # Add split resumes to parsed list
                    for idx, resume in enumerate(resumes):
                        if resume['success']:
                            parsed_resumes.append({
                                'filename': f"{filename}_resume_{idx+1}",
                                'text': resume['text'],
                                'file_type': 'pdf',
                                'combined': True,
                                'resume_number': resume.get('resume_number', idx + 1)
                            })
                        else:
                            errors.append({
                                'filename': f"{filename}_resume_{idx+1}",
                                'error': resume.get('error', 'Unknown error')
                            })
                else:
                    # Normal single file extraction
                    result = text_extractor.extract_text(filepath)
                    
                    if result['success']:
                        parsed_resumes.append({
                            'filename': filename,
                            'text': result['text'],
                            'file_type': filename.rsplit('.', 1)[1].lower(),
                            'combined': False
                        })
                    else:
                        errors.append({
                            'filename': filename,
                            'error': result.get('error', 'Unknown error')
                        })
            else:
                errors.append({
                    'filename': file.filename,
                    'error': 'Invalid file type'
                })
        
        return jsonify({
            'success': True,
            'parsed_count': len(parsed_resumes),
            'error_count': len(errors),
            'resumes': parsed_resumes,
            'errors': errors
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/analyze-resume', methods=['POST'])
def analyze_resume():
    """Analyze a single resume and extract information"""
    try:
        data = request.json
        resume_text = data.get('text', '')
        
        if not resume_text:
            return jsonify({'success': False, 'error': 'Resume text required'}), 400
        
        # Clean text
        cleaned_text = text_cleaner.clean_resume_text(resume_text)
        
        # Extract skills
        skills = skill_extractor.extract_skills_from_text(cleaned_text)
        
        # Extract keywords
        keywords = text_cleaner.extract_keywords(cleaned_text)
        
        # Extract sentences
        sentences = text_cleaner.extract_sentences(cleaned_text)
        
        return jsonify({
            'success': True,
            'data': {
                'cleaned_text': cleaned_text,
                'skills': skills,
                'keywords': keywords,
                'sentences': sentences
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/predict-role', methods=['POST'])
def predict_role():
    """Predict job role for a resume"""
    try:
        if predictor is None:
            return jsonify({
                'success': False,
                'error': 'ML model not loaded. Please train the model first.'
            }), 503
        
        data = request.json
        resume_data = data.get('resume_data', {})
        
        if not resume_data:
            return jsonify({'success': False, 'error': 'Resume data required'}), 400
        
        # Make prediction
        prediction = predictor.predict(resume_data)
        
        return jsonify({
            'success': True,
            'prediction': prediction
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/score-candidates', methods=['POST'])
def score_candidates():
    """Score and rank candidates based on job requirements"""
    try:
        if scorer is None:
            return jsonify({
                'success': False,
                'error': 'Scorer not initialized'
            }), 503
        
        data = request.json
        candidates = data.get('candidates', [])
        requirements = data.get('requirements', {})
        
        if not candidates:
            return jsonify({'success': False, 'error': 'Candidates required'}), 400
        
        if not requirements:
            return jsonify({'success': False, 'error': 'Requirements required'}), 400
        
        # Rank candidates
        ranked_candidates = scorer.rank_candidates(candidates, requirements)
        
        # Calculate statistics
        scores = [c['score'] for c in ranked_candidates]
        categories = {}
        for candidate in ranked_candidates:
            cat = candidate['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        return jsonify({
            'success': True,
            'ranked_candidates': ranked_candidates,
            'statistics': {
                'total_candidates': len(ranked_candidates),
                'average_score': sum(scores) / len(scores) if scores else 0,
                'max_score': max(scores) if scores else 0,
                'min_score': min(scores) if scores else 0,
                'category_distribution': categories
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/train-model', methods=['POST'])
def train_model():
    """Train the ML model (this is a long-running operation)"""
    try:
        # This would typically run as a background task
        # For now, return a message indicating it should be run separately
        return jsonify({
            'success': False,
            'error': 'Model training should be run separately using ml/train.py',
            'message': 'Please run: python ml/train.py'
        }), 400
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/model-status', methods=['GET'])
def model_status():
    """Check if ML model is trained and loaded"""
    try:
        model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ml/saved_models/best_model.pkl')
        model_exists = os.path.exists(model_path)
        
        return jsonify({
            'success': True,
            'model_trained': model_exists,
            'model_loaded': predictor is not None
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/export-results', methods=['POST'])
def export_results():
    """Export analysis results to CSV/Excel"""
    try:
        data = request.json
        results = data.get('results', [])
        format_type = data.get('format', 'csv')
        
        if not results:
            return jsonify({'success': False, 'error': 'No results to export'}), 400
        
        # Create results directory at project root
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        results_dir = os.path.join(project_root, 'Results')
        os.makedirs(results_dir, exist_ok=True)
        
        # Convert to DataFrame
        df = pd.DataFrame(results)
        
        # Generate filename
        import datetime
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        
        if format_type == 'csv':
            filename = f'{results_dir}/candidate_rankings_{timestamp}.csv'
            df.to_csv(filename, index=False)
        elif format_type == 'excel':
            filename = f'{results_dir}/candidate_rankings_{timestamp}.xlsx'
            df.to_excel(filename, index=False)
        else:
            return jsonify({'success': False, 'error': 'Unsupported format'}), 400
        
        # Return relative path for frontend
        relative_path = os.path.relpath(filename, project_root)
        
        return jsonify({
            'success': True,
            'filename': relative_path,
            'download_url': f'/api/download/{os.path.basename(filename)}'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/download/<filename>', methods=['GET'])
def download_file(filename):
    """Download exported file"""
    try:
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(project_root, 'Results', filename)
        
        if not os.path.exists(file_path):
            return jsonify({'success': False, 'error': 'File not found'}), 404
        
        return send_from_directory(os.path.join(project_root, 'Results'), filename, as_attachment=True)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/dataset-info', methods=['GET'])
def dataset_info():
    """Get information about the training dataset"""
    try:
        df = pd.read_csv('dataset/AI_Resume_Analyzer_Enhanced_Dataset.csv', nrows=100)
        
        return jsonify({
            'success': True,
            'columns': df.columns.tolist(),
            'shape': df.shape,
            'sample_categories': df['Category'].unique()[:10].tolist()
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# Serve static files (frontend)
@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')


@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('../frontend', path)


if __name__ == '__main__':
    initialize_components()
    app.run(debug=True, port=5000)
