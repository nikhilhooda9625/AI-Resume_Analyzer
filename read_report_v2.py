"""
Read project report with encoding fix
"""

from docx import Document
import sys

# Set UTF-8 encoding for output
sys.stdout.reconfigure(encoding='utf-8')

doc = Document('AI_Resume_Analyzer_Project_Report_Step_by_Step - Copy.docx')

print("="*70)
print("PROJECT REPORT - STRUCTURE")
print("="*70)
print()

# Get main sections
sections = []
current_section = None

for para in doc.paragraphs:
    text = para.text.strip()
    if text:
        # Check if it's a main heading (all caps or number followed by text)
        if text.isupper() or (text[0].isdigit() and len(text) < 50):
            sections.append(text)
            print(f"✓ {text}")

print()
print("="*70)
print(f"Total main sections: {len(sections)}")
print("="*70)
