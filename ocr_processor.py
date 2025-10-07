#!/usr/bin/env python3
"""
Apple Vision Framework OCR Processor
High-precision, secure OCR using Apple's Vision Framework on Mac Mini M4
"""

import os
import sys
from pathlib import Path
from typing import List, Optional
from pdf2image import convert_from_path
from ocrmac.ocrmac import OCR
import argparse


class OCRProcessor:
    """Main OCR processing class using Apple Vision Framework"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def convert_pdf_to_images(self, pdf_path: str, dpi: int = 300) -> List[str]:
        """
        Convert PDF pages to PNG images
        
        Args:
            pdf_path: Path to the PDF file
            dpi: DPI for image conversion (higher = better quality)
            
        Returns:
            List of image file paths
        """
        print(f"Converting PDF to images: {pdf_path}")
        pages = convert_from_path(pdf_path, dpi=dpi)
        image_paths = []
        
        for i, page in enumerate(pages):
            image_path = self.output_dir / f"page_{i+1}.png"
            page.save(str(image_path), 'PNG')
            image_paths.append(str(image_path))
            print(f"Saved page {i+1} as {image_path}")
        
        return image_paths
    
    def process_image(self, image_path: str, recognition_level: str = 'accurate') -> str:
        """
        Process a single image with OCR
        
        Args:
            image_path: Path to the image file
            recognition_level: OCR recognition level ('fast' or 'accurate')
            
        Returns:
            Extracted text from the image
        """
        print(f"Processing image: {image_path}")
        try:
            ocr = OCR(image_path, framework="livetext", recognition_level=recognition_level)
            text = ocr.recognize()
            return text
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return ""
    
    def process_pdf(self, pdf_path: str, recognition_level: str = 'accurate', 
                   dpi: int = 300) -> str:
        """
        Process entire PDF with OCR
        
        Args:
            pdf_path: Path to the PDF file
            recognition_level: OCR recognition level
            dpi: DPI for image conversion
            
        Returns:
            Combined text from all pages
        """
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        # Convert PDF to images
        image_paths = self.convert_pdf_to_images(pdf_path, dpi)
        
        # Process each image with OCR
        all_text = []
        for i, image_path in enumerate(image_paths):
            print(f"Processing page {i+1}/{len(image_paths)}")
            text = self.process_image(image_path, recognition_level)
            all_text.append(f"--- Page {i+1} ---\n{text}\n")
        
        # Clean up temporary images
        for image_path in image_paths:
            try:
                os.remove(image_path)
            except OSError:
                pass
        
        return "\n".join(all_text)
    
    def save_text(self, text: str, output_file: str) -> None:
        """Save extracted text to file"""
        output_path = self.output_dir / output_file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Text saved to: {output_path}")


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description="Apple Vision Framework OCR Processor")
    parser.add_argument("pdf_path", help="Path to PDF file to process")
    parser.add_argument("-o", "--output", default="extracted_text.txt", 
                       help="Output filename (default: extracted_text.txt)")
    parser.add_argument("-r", "--recognition", choices=['fast', 'accurate'], 
                       default='accurate', help="OCR recognition level")
    parser.add_argument("-d", "--dpi", type=int, default=300, 
                       help="DPI for image conversion (default: 300)")
    parser.add_argument("--output-dir", default="output", 
                       help="Output directory (default: output)")
    
    args = parser.parse_args()
    
    # Initialize processor
    processor = OCRProcessor(args.output_dir)
    
    try:
        # Process PDF
        print(f"Starting OCR processing of: {args.pdf_path}")
        extracted_text = processor.process_pdf(
            args.pdf_path, 
            args.recognition, 
            args.dpi
        )
        
        # Save results
        processor.save_text(extracted_text, args.output)
        print("OCR processing completed successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
