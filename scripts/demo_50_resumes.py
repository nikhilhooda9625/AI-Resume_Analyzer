"""
Complete Demo: Process 50 Resumes from Combined PDF
Shows full workflow: Split -> Analyze -> Predict -> Score
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from resume_parser.split_pdf_resumes import PDFResumeSplitter
from ml.predict import ResumePredictor
from nlp.skill_extractor import SkillExtractor
from nlp.text_cleaner import TextCleaner
import pandas as pd
from datetime import datetime

print("="*70)
print("AI RESUME ANALYZER - 50 RESUMES DEMO")
print("="*70)
print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# Step 1: Load and split the combined PDF
print("STEP 1: Loading and Splitting Combined PDF")
print("-"*70)

pdf_path = 'dataset/sample_resumes/50_sample_resumes_combined.pdf'
if not os.path.exists(pdf_path):
    print(f"Error: File not found: {pdf_path}")
    sys.exit(1)

splitter = PDFResumeSplitter()
resumes = splitter.split_by_page(pdf_path)

print(f"[OK] Successfully split PDF into {len(resumes)} resumes")
print()

# Step 2: Initialize ML components
print("STEP 2: Initializing ML Components")
print("-"*70)

try:
    predictor = ResumePredictor()
    skill_extractor = SkillExtractor()
    text_cleaner = TextCleaner()
    print("[OK] ML model loaded successfully")
    print("[OK] NLP components initialized")
except Exception as e:
    print(f"[ERROR] Error loading ML components: {e}")
    print("Please train the model first: cd ml && python train.py")
    sys.exit(1)

print()

# Step 3: Process each resume
print("STEP 3: Processing Resumes")
print("-"*70)

results = []
errors = []

for i, resume_data in enumerate(resumes, 1):
    try:
        if not resume_data['success']:
            errors.append({
                'resume_number': i,
                'error': resume_data.get('error', 'Unknown error')
            })
            continue
        
        text = resume_data['text']
        
        # Clean text
        cleaned_text = text_cleaner.clean_resume_text(text)
        
        # Extract skills
        skills = skill_extractor.extract_skills_from_text(cleaned_text)
        
        # Prepare data for prediction
        resume_dict = {
            'Resume_str': cleaned_text,
            'Skills': '|'.join(skills) if skills else 'Not Mentioned',
            'Experience_Years': 0,  # Will try to extract
            'Graduation_Year': 0
        }
        
        # Predict job role
        prediction = predictor.predict(resume_dict)
        
        results.append({
            'Resume_Number': i,
            'Page_Number': resume_data.get('page_number', i),
            'Predicted_Role': prediction['predicted_role'],
            'Confidence': f"{prediction['confidence']:.2%}",
            'Top_3_Predictions': ', '.join([f"{p['role']} ({p['probability']:.2%})" for p in prediction['top_3_predictions']]),
            'Skills': ', '.join(skills[:5]) if skills else 'None',
            'Skill_Count': len(skills),
            'Text_Length': len(cleaned_text)
        })
        
        if i % 10 == 0:
            print(f"  Processed {i}/{len(resumes)} resumes...")
        
    except Exception as e:
        errors.append({
            'resume_number': i,
            'error': str(e)
        })
        print(f"  ✗ Error processing resume {i}: {e}")

print(f"[OK] Processed {len(results)} resumes successfully")
print(f"[ERROR] Errors: {len(errors)}")
print()

# Step 4: Display results
print("STEP 4: Results Summary")
print("-"*70)

# Convert to DataFrame
df = pd.DataFrame(results)

# Role distribution
print("\nPredicted Job Roles Distribution:")
print("-"*70)
role_counts = df['Predicted_Role'].value_counts()
for role, count in role_counts.head(10).items():
    percentage = (count / len(df)) * 100
    print(f"  {role}: {count} ({percentage:.1f}%)")

# Statistics
print("\nStatistics:")
print("-"*70)
print(f"  Total Resumes: {len(df)}")
print(f"  Average Confidence: {df['Confidence'].str.rstrip('%').astype(float).mean():.2%}")
print(f"  Average Skills per Resume: {df['Skill_Count'].mean():.1f}")
print(f"  Average Text Length: {df['Text_Length'].mean():.0f} characters")

# Show sample predictions
print("\nSample Predictions (First 5):")
print("-"*70)
for idx, row in df.head(5).iterrows():
    print(f"\nResume {row['Resume_Number']}:")
    print(f"  Predicted Role: {row['Predicted_Role']}")
    print(f"  Confidence: {row['Confidence']}")
    print(f"  Skills: {row['Skills']}")
    print(f"  Top 3: {row['Top_3_Predictions']}")

# Step 5: Save results
print("\n" + "-"*70)
print("STEP 5: Saving Results")
print("-"*70)

output_file = f"50_resumes_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
df.to_csv(output_file, index=False)
print(f"✓ Results saved to: {output_file}")

print()
print("="*70)
print("DEMO COMPLETE!")
print("="*70)
print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()
print("Summary:")
print(f"  - Processed {len(results)} out of {len(resumes)} resumes")
print(f"  - Identified {len(role_counts)} unique job roles")
print(f"  - Average prediction confidence: {df['Confidence'].str.rstrip('%').astype(float).mean():.2%}")
print(f"  - Results saved to {output_file}")
