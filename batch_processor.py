#!/usr/bin/env python3
"""
Batch OCR Processor for Multiple PDFs
Process multiple PDF files using Apple Vision Framework
"""

import os
import sys
import time
from pathlib import Path
from typing import List, Dict
import argparse
from ocr_processor import OCRProcessor


class BatchOCRProcessor:
    """Batch processing for multiple PDF files"""
    
    def __init__(self, input_dir: str, output_dir: str = "batch_output"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.processor = OCRProcessor(str(self.output_dir))
    
    def find_pdf_files(self) -> List[Path]:
        """Find all PDF files in the input directory"""
        pdf_files = []
        for file_path in self.input_dir.rglob("*.pdf"):
            if file_path.is_file():
                pdf_files.append(file_path)
        return sorted(pdf_files)
    
    def process_single_pdf(self, pdf_path: Path, recognition_level: str = 'accurate', 
                          dpi: int = 300) -> Dict:
        """Process a single PDF and return results"""
        start_time = time.time()
        
        try:
            print(f"\n{'='*60}")
            print(f"Processing: {pdf_path.name}")
            print(f"{'='*60}")
            
            # Process the PDF
            extracted_text = self.processor.process_pdf(
                str(pdf_path), 
                recognition_level, 
                dpi
            )
            
            # Save individual results
            output_filename = f"{pdf_path.stem}_extracted.txt"
            self.processor.save_text(extracted_text, output_filename)
            
            processing_time = time.time() - start_time
            
            return {
                'file': pdf_path.name,
                'status': 'success',
                'text_length': len(extracted_text),
                'processing_time': processing_time,
                'output_file': output_filename
            }
            
        except Exception as e:
            processing_time = time.time() - start_time
            return {
                'file': pdf_path.name,
                'status': 'error',
                'error': str(e),
                'processing_time': processing_time,
                'output_file': None
            }
    
    def process_batch(self, recognition_level: str = 'accurate', dpi: int = 300) -> List[Dict]:
        """Process all PDF files in the input directory"""
        pdf_files = self.find_pdf_files()
        
        if not pdf_files:
            print(f"No PDF files found in {self.input_dir}")
            return []
        
        print(f"Found {len(pdf_files)} PDF files to process")
        print(f"Output directory: {self.output_dir}")
        
        results = []
        total_start_time = time.time()
        
        for i, pdf_path in enumerate(pdf_files, 1):
            print(f"\nProgress: {i}/{len(pdf_files)}")
            result = self.process_single_pdf(pdf_path, recognition_level, dpi)
            results.append(result)
            
            # Print status
            if result['status'] == 'success':
                print(f"✓ Success: {result['text_length']} characters extracted in {result['processing_time']:.2f}s")
            else:
                print(f"✗ Error: {result['error']}")
        
        total_time = time.time() - total_start_time
        self._print_summary(results, total_time)
        
        return results
    
    def _print_summary(self, results: List[Dict], total_time: float) -> None:
        """Print processing summary"""
        successful = [r for r in results if r['status'] == 'success']
        failed = [r for r in results if r['status'] == 'error']
        
        print(f"\n{'='*60}")
        print("BATCH PROCESSING SUMMARY")
        print(f"{'='*60}")
        print(f"Total files processed: {len(results)}")
        print(f"Successful: {len(successful)}")
        print(f"Failed: {len(failed)}")
        print(f"Total processing time: {total_time:.2f} seconds")
        
        if successful:
            total_chars = sum(r['text_length'] for r in successful)
            avg_time = sum(r['processing_time'] for r in successful) / len(successful)
            print(f"Total characters extracted: {total_chars:,}")
            print(f"Average processing time per file: {avg_time:.2f} seconds")
        
        if failed:
            print(f"\nFailed files:")
            for result in failed:
                print(f"  - {result['file']}: {result['error']}")
        
        # Save summary to file
        self._save_summary(results, total_time)
    
    def _save_summary(self, results: List[Dict], total_time: float) -> None:
        """Save processing summary to file"""
        summary_file = self.output_dir / "batch_summary.txt"
        
        with open(summary_file, 'w') as f:
            f.write("BATCH OCR PROCESSING SUMMARY\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Processing date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total files: {len(results)}\n")
            f.write(f"Successful: {len([r for r in results if r['status'] == 'success'])}\n")
            f.write(f"Failed: {len([r for r in results if r['status'] == 'error'])}\n")
            f.write(f"Total time: {total_time:.2f} seconds\n\n")
            
            f.write("DETAILED RESULTS:\n")
            f.write("-" * 30 + "\n")
            for result in results:
                f.write(f"File: {result['file']}\n")
                f.write(f"Status: {result['status']}\n")
                if result['status'] == 'success':
                    f.write(f"Characters: {result['text_length']}\n")
                    f.write(f"Time: {result['processing_time']:.2f}s\n")
                    f.write(f"Output: {result['output_file']}\n")
                else:
                    f.write(f"Error: {result['error']}\n")
                f.write("\n")
        
        print(f"\nSummary saved to: {summary_file}")


def main():
    """Main CLI interface for batch processing"""
    parser = argparse.ArgumentParser(description="Batch OCR Processor for Multiple PDFs")
    parser.add_argument("input_dir", help="Directory containing PDF files to process")
    parser.add_argument("-o", "--output-dir", default="batch_output", 
                       help="Output directory (default: batch_output)")
    parser.add_argument("-r", "--recognition", choices=['fast', 'accurate'], 
                       default='accurate', help="OCR recognition level")
    parser.add_argument("-d", "--dpi", type=int, default=300, 
                       help="DPI for image conversion (default: 300)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_dir):
        print(f"Error: Input directory not found: {args.input_dir}")
        sys.exit(1)
    
    # Initialize batch processor
    batch_processor = BatchOCRProcessor(args.input_dir, args.output_dir)
    
    try:
        # Process all PDFs
        results = batch_processor.process_batch(args.recognition, args.dpi)
        
        if not results:
            print("No PDF files found to process.")
        else:
            print(f"\nBatch processing completed! Check {args.output_dir} for results.")
            
    except KeyboardInterrupt:
        print("\n\nBatch processing interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"Error during batch processing: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
