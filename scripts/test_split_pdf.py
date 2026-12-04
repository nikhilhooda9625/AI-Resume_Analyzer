"""
Test script to split combined PDF resumes
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from resume_parser.split_pdf_resumes import PDFResumeSplitter

# Test with the 50 sample resumes PDF
pdf_path = 'dataset/sample_resumes/50_sample_resumes_combined.pdf'

if not os.path.exists(pdf_path):
    print(f"Error: File not found: {pdf_path}")
    sys.exit(1)

print(f"Testing PDF splitter with: {pdf_path}")
print("="*70)

splitter = PDFResumeSplitter()

# Try different splitting methods
print("\n1. Testing split_by_page()...")
resumes_page = splitter.split_by_page(pdf_path)
print(f"   Found {len(resumes_page)} resumes (by page)")
for i, resume in enumerate(resumes_page[:3]):  # Show first 3
    if resume['success']:
        text_preview = resume['text'][:100].replace('\n', ' ')
        print(f"   Resume {i+1}: {text_preview}...")

print("\n2. Testing split_by_keywords()...")
resumes_keywords = splitter.split_by_keywords(pdf_path)
print(f"   Found {len(resumes_keywords)} resumes (by keywords)")
for i, resume in enumerate(resumes_keywords[:3]):  # Show first 3
    if resume['success']:
        text_preview = resume['text'][:100].replace('\n', ' ')
        print(f"   Resume {i+1}: {text_preview}...")

print("\n3. Testing split_by_page_breaks()...")
resumes_breaks = splitter.split_by_page_breaks(pdf_path)
print(f"   Found {len(resumes_breaks)} resumes (by page breaks)")
for i, resume in enumerate(resumes_breaks[:3]):  # Show first 3
    if resume['success']:
        text_preview = resume['text'][:100].replace('\n', ' ')
        print(f"   Resume {i+1}: {text_preview}...")

print("\n" + "="*70)
print("Recommendation: Use the method that gives ~50 resumes")
print("="*70)
