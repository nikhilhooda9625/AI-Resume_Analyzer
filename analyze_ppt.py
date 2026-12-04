"""
Analyze PowerPoint to identify required images
"""

from pptx import Presentation
import os

prs = Presentation('AI_Resume_Analyzer_Final.pptx')

print("="*70)
print("POWERPOINT ANALYSIS - IMAGE REQUIREMENTS")
print("="*70)
print(f"\nTotal slides: {len(prs.slides)}\n")

for i, slide in enumerate(prs.slides, 1):
    print(f"\n{'='*70}")
    print(f"SLIDE {i}")
    print(f"{'='*70}")
    
    # Get title
    if slide.shapes.title:
        print(f"Title: {slide.shapes.title.text}")
    else:
        # Try to find title from first text box
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                print(f"Title: {shape.text[:50]}...")
                break
    
    # Check for images
    images = []
    text_content = []
    
    for shape in slide.shapes:
        if shape.shape_type == 13:  # Picture
            images.append("Image placeholder found")
        if hasattr(shape, "text"):
            text_content.append(shape.text)
    
    # Check for image placeholders in text
    has_placeholder = any('image' in text.lower() for text in text_content)
    has_insert = any('insert' in text.lower() for text in text_content)
    has_placeholder_box = any('placeholder' in text.lower() for text in text_content)
    
    print(f"Images present: {len(images)}")
    print(f"Has image placeholder: {has_placeholder}")
    print(f"Has 'insert' text: {has_insert}")
    
    # Print text content
    print(f"\nText content preview:")
    for text in text_content[:3]:
        if text.strip():
            print(f"  - {text[:100].encode('ascii', 'ignore').decode('ascii')}...")
    
    print(f"\nNeeds image: {'YES' if (has_placeholder or has_insert or has_placeholder_box) else 'NO'}")
