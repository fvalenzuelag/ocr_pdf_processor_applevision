#!/usr/bin/env python3
"""
Extract clean text from OCR results
"""

import re
import ast
from pathlib import Path

def extract_clean_text(ocr_file_path):
    """Extract clean text from OCR results file"""
    clean_text = []
    
    with open(ocr_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by page markers
    pages = content.split('--- Page')
    
    for i, page in enumerate(pages):
        if not page.strip():
            continue
            
        # Extract page number
        page_match = re.search(r'(\d+) ---', page)
        page_num = page_match.group(1) if page_match else str(i)
        
        clean_text.append(f"\n=== PAGE {page_num} ===\n")
        
        # Find all text tuples in the page
        # Look for patterns like ('text', confidence, [coordinates])
        text_pattern = r"\('([^']+)',\s*[\d.]+,\s*\[[^\]]+\]\)"
        matches = re.findall(text_pattern, page)
        
        # Join all text with spaces
        page_text = ' '.join(matches)
        clean_text.append(page_text)
    
    return '\n'.join(clean_text)

def process_ocr_file(input_file, output_file):
    """Process a single OCR file and save clean text"""
    print(f"Processing: {input_file}")
    
    try:
        clean_text = extract_clean_text(input_file)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(clean_text)
        
        print(f"SUCCESS: Clean text saved to: {output_file}")
        return True
        
    except Exception as e:
        print(f"ERROR: Error processing {input_file}: {e}")
        return False

def main():
    """Process all OCR files in batch_test_output directory"""
    input_dir = Path("batch_test_output")
    output_dir = Path("clean_text_output")
    
    # Create output directory
    output_dir.mkdir(exist_ok=True)
    
    # Find all extracted text files
    ocr_files = list(input_dir.glob("*_extracted.txt"))
    
    if not ocr_files:
        print("No OCR files found in batch_test_output directory")
        return
    
    print(f"Found {len(ocr_files)} OCR files to process")
    
    success_count = 0
    
    for ocr_file in ocr_files:
        # Create output filename
        clean_filename = ocr_file.stem.replace("_extracted", "_clean")
        output_file = output_dir / f"{clean_filename}.txt"
        
        if process_ocr_file(ocr_file, output_file):
            success_count += 1
    
    print(f"\nSUCCESS: Successfully processed {success_count}/{len(ocr_files)} files")
    print(f"Clean text files saved in: {output_dir}")

if __name__ == "__main__":
    main()
