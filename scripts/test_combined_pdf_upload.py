"""
Test script to upload combined PDF via API
"""

import requests
import os

# Start the backend first (in a separate terminal)
# cd backend && python app.py

API_URL = "http://127.0.0.1:5000/api/upload-resumes"
PDF_PATH = "50_sample_resumes_combined.pdf"

if not os.path.exists(PDF_PATH):
    print(f"Error: File not found: {PDF_PATH}")
    exit(1)

print(f"Uploading: {PDF_PATH}")
print("To: " + API_URL)
print("="*70)

try:
    with open(PDF_PATH, 'rb') as f:
        files = {'files': (PDF_PATH, f, 'application/pdf')}
        data = {
            'combined_pdf': 'true',
            'split_method': 'page'
        }
        
        response = requests.post(API_URL, files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Success!")
            print(f"  Parsed: {result['parsed_count']} resumes")
            print(f"  Errors: {result['error_count']}")
            
            print("\nFirst 3 resumes:")
            for i, resume in enumerate(result['resumes'][:3]):
                text_preview = resume['text'][:80].replace('\n', ' ')
                print(f"  {i+1}. {resume['filename']}: {text_preview}...")
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.json())

except Exception as e:
    print(f"✗ Error: {str(e)}")
    print("\nMake sure the backend is running:")
    print("  cd backend")
    print("  python app.py")
