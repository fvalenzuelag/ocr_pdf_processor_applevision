#!/usr/bin/env python3
"""
Example Usage Script for Apple Vision Framework OCR Project
Demonstrates various ways to use the OCR processing tools
"""

import os
import sys
from pathlib import Path
from ocr_processor import OCRProcessor
from batch_processor import BatchOCRProcessor
from image_preprocessor import ImagePreprocessor
from encryption_utils import SecureEncryption


def example_single_pdf_processing():
    """Example: Process a single PDF file"""
    print("=== Single PDF Processing Example ===")
    
    # Initialize processor
    processor = OCRProcessor("example_output")
    
    # Example PDF path (replace with your actual PDF)
    pdf_path = "sample_document.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Sample PDF not found: {pdf_path}")
        print("Please place a PDF file named 'sample_document.pdf' in the current directory")
        return
    
    try:
        # Process PDF with high accuracy
        print(f"Processing PDF: {pdf_path}")
        extracted_text = processor.process_pdf(pdf_path, recognition_level='accurate', dpi=300)
        
        # Save results
        processor.save_text(extracted_text, "example_extracted.txt")
        print(f"✓ Extracted {len(extracted_text)} characters")
        print(f"✓ Results saved to: example_output/example_extracted.txt")
        
    except Exception as e:
        print(f"Error processing PDF: {e}")


def example_batch_processing():
    """Example: Batch process multiple PDFs"""
    print("\n=== Batch Processing Example ===")
    
    # Create sample directory structure
    sample_dir = Path("sample_pdfs")
    sample_dir.mkdir(exist_ok=True)
    
    print(f"Looking for PDFs in: {sample_dir}")
    print("Place PDF files in the 'sample_pdfs' directory to test batch processing")
    
    # Initialize batch processor
    batch_processor = BatchOCRProcessor(str(sample_dir), "batch_example_output")
    
    try:
        # Process all PDFs
        results = batch_processor.process_batch(recognition_level='accurate', dpi=300)
        
        if results:
            print(f"✓ Processed {len(results)} files")
            successful = [r for r in results if r['status'] == 'success']
            print(f"✓ {len(successful)} files processed successfully")
        else:
            print("No PDF files found in sample_pdfs directory")
            
    except Exception as e:
        print(f"Error in batch processing: {e}")


def example_image_preprocessing():
    """Example: Preprocess images for better OCR"""
    print("\n=== Image Preprocessing Example ===")
    
    # Example image path (replace with your actual image)
    image_path = "sample_image.png"
    
    if not os.path.exists(image_path):
        print(f"Sample image not found: {image_path}")
        print("Please place an image file named 'sample_image.png' in the current directory")
        return
    
    preprocessor = ImagePreprocessor()
    
    try:
        # Apply full preprocessing pipeline
        print(f"Preprocessing image: {image_path}")
        enhanced_image = preprocessor.full_preprocessing(
            image_path,
            contrast_alpha=1.5,
            denoise_method='bilateral',
            sharpen_strength=1.0,
            correct_skew=True
        )
        
        print(f"✓ Enhanced image saved to: {enhanced_image}")
        print("You can now use this enhanced image for better OCR results")
        
    except Exception as e:
        print(f"Error preprocessing image: {e}")


def example_secure_encryption():
    """Example: Encrypt OCR results for security"""
    print("\n=== Secure Encryption Example ===")
    
    # Sample text to encrypt
    sample_text = "This is sensitive OCR extracted text that needs to be encrypted for security."
    
    encryption = SecureEncryption()
    
    try:
        # Method 1: Generate random key
        print("Method 1: Random key encryption")
        encrypted_file, key_file = encryption.secure_encrypt_ocr_result(
            sample_text, 
            "secure_output.bin"
        )
        print(f"✓ Encrypted file: {encrypted_file}")
        print(f"✓ Key file: {key_file}")
        
        # Method 2: Password-based encryption
        print("\nMethod 2: Password-based encryption")
        password = input("Enter your secure password: ")  # Get password from user
        encrypted_file2, key_file2 = encryption.secure_encrypt_ocr_result(
            sample_text,
            "password_encrypted.bin",
            use_password=True,
            password=password
        )
        print(f"✓ Password-encrypted file: {encrypted_file2}")
        print(f"✓ Key file: {key_file2}")
        
        # Demonstrate decryption
        print("\nTesting decryption...")
        encryption.load_key(key_file)
        decrypted_text = encryption.decrypt_text(encryption.encrypt_text(sample_text))
        print(f"✓ Decryption test successful: {decrypted_text[:50]}...")
        
    except Exception as e:
        print(f"Error with encryption: {e}")


def example_complete_workflow():
    """Example: Complete OCR workflow with preprocessing and encryption"""
    print("\n=== Complete Workflow Example ===")
    
    # This demonstrates a complete workflow:
    # 1. Preprocess image for better OCR
    # 2. Process PDF with OCR
    # 3. Encrypt results for security
    
    print("Complete workflow would include:")
    print("1. Image preprocessing for better quality")
    print("2. PDF to image conversion")
    print("3. OCR processing with Apple Vision Framework")
    print("4. Text extraction and formatting")
    print("5. Secure encryption of results")
    print("6. Secure key management")
    
    print("\nTo run a complete workflow:")
    print("python ocr_processor.py document.pdf --recognition accurate")
    print("python encryption_utils.py secure-encrypt output/extracted_text.txt secure_output.bin")


def main():
    """Run all examples"""
    print("Apple Vision Framework OCR - Example Usage")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("requirements.txt"):
        print("Error: Please run this script from the project root directory")
        sys.exit(1)
    
    # Run examples
    example_single_pdf_processing()
    example_batch_processing()
    example_image_preprocessing()
    example_secure_encryption()
    example_complete_workflow()
    
    print("\n" + "=" * 50)
    print("Example usage completed!")
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Place sample PDFs in the current directory")
    print("3. Run: python ocr_processor.py your_document.pdf")
    print("4. Check the README.md for detailed usage instructions")


if __name__ == "__main__":
    main()
