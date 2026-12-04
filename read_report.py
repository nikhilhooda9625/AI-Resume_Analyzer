"""
Read project report to understand current content
"""

from docx import Document

doc = Document('AI_Resume_Analyzer_Project_Report_Step_by_Step - Copy.docx')

print("="*70)
print("PROJECT REPORT - TABLE OF CONTENTS")
print("="*70)
print()

for i, para in enumerate(doc.paragraphs):
    if para.text.strip():
        print(f"{i+1}. {para.text}")
