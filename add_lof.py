"""
Add new List of Figures to the document
"""

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document('AI_Resume_Analyzer_Project_Report_Step_by_Step - Copy.docx')

# Find where to insert (after Table of Contents)
insert_index = None
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip().upper()
    if 'LIST OF TABLES' in text:
        insert_index = i
        print(f"Found LIST OF TABLES at paragraph {i}")
        break

if insert_index is not None:
    # Insert List of Figures before List of Tables
    lof_content = [
        ("LIST OF FIGURES", "Heading 1"),
        ("", ""),
        ("Figure 1.1  System Architecture Diagram", "12"),
        ("Figure 1.2  Project Overview Flowchart", "13"),
        ("Figure 2.1  Supervised Resume Classification Workflow", "18"),
        ("Figure 2.2  Dataset Distribution - Job Role Categories", "19"),
        ("Figure 2.3  Feature Correlation Matrix", "20"),
        ("Figure 2.4  Model Accuracy Comparison", "21"),
        ("Figure 2.5  Model Performance Metrics Comparison", "22"),
        ("Figure 2.6  Confusion Matrix for Random Forest", "23"),
        ("Figure 3.1  Optimal Number of Clusters - Elbow Method and Silhouette Analysis", "28"),
        ("Figure 3.2  K-Means Clustering Visualization (PCA)", "29"),
        ("Figure 3.3  HMM Transition Matrix Heatmap", "31"),
        ("Figure 3.4  HMM State Distribution", "32"),
        ("Figure 4.1  Clustering vs HMM Suitability Comparison", "36"),
        ("Figure 4.2  Multi-dimensional Comparison Radar Chart", "37"),
        ("Figure 5.1  Web Application Dashboard Screenshot", "40"),
        ("Figure 5.2  Resume Upload Interface Screenshot", "41"),
        ("Figure 5.3  Analysis Results Screenshot", "42"),
        ("Figure 5.4  Candidate Rankings Screenshot", "43"),
        ("Figure 5.5  Sample Results Visualization", "44"),
    ]
    
    # Insert paragraphs in reverse order
    for content, page in reversed(lof_content):
        if content:
            new_para = doc.paragraphs[insert_index].insert_paragraph_before(content)
            if content == "LIST OF FIGURES":
                new_para.style = doc.styles['Heading 1']
        else:
            new_para = doc.paragraphs[insert_index].insert_paragraph_before(f"            {page}")
    
    print("New List of Figures added successfully")
else:
    print("Could not find insertion point")

# Save the document
doc.save('AI_Resume_Analyzer_Project_Report_Step_by_Step - Copy.docx')
print("Document saved")
