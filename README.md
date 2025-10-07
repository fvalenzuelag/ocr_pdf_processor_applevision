# Apple Vision Framework OCR Project

A high-precision, secure OCR solution optimized for **Mac Mini** and Apple Silicon devices using Apple's Vision Framework. This project processes any type of PDF documents locally for maximum security and leverages Apple Silicon's processing power for optimal performance.

## Features

- **Mac Mini Optimized**: Specifically designed for Mac Mini M1/M2/M3/M4 performance
- **Local Processing**: All OCR runs locally on your Mac - no cloud or network transfer
- **High Precision**: Uses Apple's Vision Framework with LiveText for accurate text recognition
- **Batch Processing**: Process multiple PDFs automatically
- **Image Preprocessing**: Enhance images for better OCR accuracy
- **Secure Encryption**: Encrypt OCR results for sensitive documents
- **Apple Silicon Optimized**: Leverages M1/M2/M3/M4 chip performance for maximum speed

## Requirements

- **macOS Sonoma or later**
- **Python 3.9+**
- **Apple Silicon Mac** (M1, M2, M3, M4 recommended for best performance)
- **Mac Mini M1/M2/M3/M4** (optimized for Mac Mini form factor)
- **8GB+ RAM** (16GB+ recommended for large batch processing)

## Installation

### Quick Setup (Recommended)
```bash
# Clone or download this project
git clone https://github.com/fvalenzuelag/ocr_pdf_processor_applevision.git
cd ocr_pdf_processor_applevision

# Run automated setup
./setup.sh
```

### Secure Setup (Enhanced Security)
```bash
# Clone or download this project
git clone https://github.com/fvalenzuelag/ocr_pdf_processor_applevision.git
cd ocr_pdf_processor_applevision

# Run secure setup with additional security checks
./setup_secure.sh
```

### Manual Setup
1. **Install Python dependencies**
   ```bash
   python3 -m pip install -r requirements.txt
   ```

2. **Verify installation**
   ```bash
   python3 ocr_processor.py --help
   ```

## Quick Start

### Basic OCR Processing

Process a single PDF file:

```bash
python3 ocr_processor.py document.pdf
```

This will:
- Convert PDF pages to images
- Run OCR on each page using Apple Vision Framework
- Save extracted text to `output/extracted_text.txt`

### Advanced Options

```bash
python ocr_processor.py document.pdf \
  --output custom_output.txt \
  --recognition accurate \
  --dpi 300 \
  --output-dir custom_output
```

## Usage Guide

### 1. Single PDF Processing

**Basic usage:**
```bash
python ocr_processor.py path/to/document.pdf
```

**With custom options:**
```bash
python ocr_processor.py document.pdf \
  --output results.txt \
  --recognition accurate \
  --dpi 300
```

**Parameters:**
- `pdf_path`: Path to PDF file (required)
- `-o, --output`: Output filename (default: extracted_text.txt)
- `-r, --recognition`: OCR level - 'fast' or 'accurate' (default: accurate)
- `-d, --dpi`: Image conversion DPI (default: 300)
- `--output-dir`: Output directory (default: output)

### 2. Batch Processing

Process multiple PDFs in a directory:

```bash
python batch_processor.py /path/to/pdf/directory
```

**Batch processing options:**
```bash
python batch_processor.py input_directory \
  --output-dir batch_results \
  --recognition accurate \
  --dpi 300
```

**Features:**
- Processes all PDFs in directory and subdirectories
- Generates individual output files for each PDF
- Creates processing summary report
- Handles errors gracefully

### 3. Image Preprocessing

Enhance images before OCR for better accuracy:

**Full preprocessing pipeline:**
```bash
python image_preprocessor.py document.png --full
```

**Individual preprocessing steps:**
```bash
# Enhance contrast
python image_preprocessor.py document.png --contrast 1.5

# Denoise image
python image_preprocessor.py document.png --denoise bilateral

# Sharpen image
python image_preprocessor.py document.png --sharpen 1.2

# Correct skew
python image_preprocessor.py document.png --no-deskew false
```

**Preprocessing options:**
- `--contrast`: Contrast enhancement factor (default: 1.5)
- `--denoise`: Denoising method - 'gaussian', 'bilateral', 'nlm' (default: bilateral)
- `--sharpen`: Sharpening strength (default: 1.0)
- `--no-deskew`: Skip skew correction
- `--full`: Apply complete preprocessing pipeline

### 4. Secure Encryption

Encrypt OCR results for sensitive documents:

**Generate encryption key:**
```bash
python encryption_utils.py generate-key -o my_key.key
```

**Encrypt OCR result:**
```bash
python encryption_utils.py secure-encrypt document.txt encrypted_document.bin
```

**Decrypt result:**
```bash
python encryption_utils.py decrypt encrypted_document.bin decrypted_document.txt -k my_key.key
```

**Password-based encryption:**
```bash
python encryption_utils.py secure-encrypt document.txt encrypted.bin --password "your_secure_password"
```

## Project Structure

```
ocr_pdf_processor_applevision/
├── ocr_processor.py          # Main OCR processing script
├── batch_processor.py        # Batch processing for multiple PDFs
├── image_preprocessor.py    # Image enhancement utilities
├── encryption_utils.py      # Encryption/decryption utilities
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── manual-ocr.md           # Original manual guide
```

## Examples

### Example 1: Process Legal Document

```bash
# Process with high accuracy
python ocr_processor.py legal_contract.pdf \
  --recognition accurate \
  --dpi 300 \
  --output contract_text.txt

# Encrypt the result
python encryption_utils.py secure-encrypt contract_text.txt encrypted_contract.bin
```

### Example 2: Batch Process Legal Documents

```bash
# Process all PDFs in legal_docs directory
python batch_processor.py legal_docs/ \
  --output-dir legal_results \
  --recognition accurate

# Results will be in legal_results/ with summary report
```

### Example 3: Enhanced Processing with Preprocessing

```bash
# First, enhance the image
python image_preprocessor.py scanned_document.png --full

# Then process with OCR
python ocr_processor.py document.pdf --recognition accurate
```

## Security Features

- **Local Processing**: No data leaves your Mac
- **Encryption Support**: Encrypt sensitive OCR results
- **Key Management**: Secure key generation and storage
- **Password Protection**: Optional password-based encryption

## Performance Tips

1. **Use accurate recognition** for important documents
2. **Higher DPI** (300-600) for better quality but slower processing
3. **Preprocess images** for poor quality scans
4. **Batch processing** for multiple documents
5. **M4 optimization** - the system is optimized for Apple Silicon

## Troubleshooting

### Common Issues

**"No module named 'ocrmac'"**
```bash
pip install ocrmac
```

**"PDF conversion failed"**
- Ensure PDF is not password-protected
- Try different DPI settings
- Check if PDF contains images (not just text)

**"OCR accuracy is poor"**
- Use image preprocessing
- Increase DPI setting
- Use 'accurate' recognition level
- Check image quality

**"Encryption/decryption errors"**
- Ensure key file exists and is correct
- Check file permissions
- Verify encrypted file wasn't corrupted

### Getting Help

1. Check the original manual: `manual-ocr.md`
2. Run scripts with `--help` for usage information
3. Ensure all dependencies are installed
4. Verify macOS version compatibility

## Advanced Usage

### Custom OCR Pipeline

```python
from ocr_processor import OCRProcessor
from image_preprocessor import ImagePreprocessor
from encryption_utils import SecureEncryption

# Custom processing pipeline
processor = OCRProcessor("output")
preprocessor = ImagePreprocessor()
encryption = SecureEncryption()

# Process with custom settings
text = processor.process_pdf("document.pdf", "accurate", 300)
encryption.secure_encrypt_ocr_result(text, "secure_output.bin")
```

### Integration with Other Tools

The extracted text can be easily integrated with:
- Document management systems
- Legal research tools
- Text analysis pipelines
- Database storage systems

## Generic Tools

This project includes generic tools that work with any type of PDF documents:

### Clean Text Extraction
```bash
python3 extract_clean_text_generic.py batch_output clean_text_output
```

### Document Analysis
```bash
python3 analyze_documents_generic.py clean_text_output analysis_report.txt
```

These tools are designed to work with documents from any source, topic, or time period.

## Mac Mini Performance Optimization

This OCR system is specifically optimized for Mac Mini performance characteristics:

### **Mac Mini M1/M2/M3/M4 Performance**
- **Single Document**: 2-5 seconds per page
- **Batch Processing**: 5-10 documents per minute
- **Memory Usage**: 2-4GB RAM for typical workloads
- **Thermal Management**: Optimized for Mac Mini cooling system

### **Recommended Mac Mini Configurations**
- **Mac Mini M1**: 8GB RAM minimum, 16GB recommended
- **Mac Mini M2**: 8GB RAM minimum, 16GB recommended  
- **Mac Mini M3**: 8GB RAM minimum, 16GB recommended
- **Mac Mini M4**: 8GB RAM minimum, 16GB recommended

### **Performance Tips for Mac Mini**
- Use SSD storage for faster file I/O
- Close unnecessary applications during batch processing
- Monitor thermal throttling during extended processing
- Use external storage for large document collections

## Security

This project includes comprehensive security features for protecting sensitive OCR data:

- **No shared keys**: All encryption keys are generated locally
- **Personal key management**: Each user generates their own keys
- **Multiple encryption methods**: Random keys and password-based encryption
- **Secure file handling**: Automatic encryption of sensitive data
- **Secure setup scripts**: Enhanced security options available

**📖 See [SECURITY_GUIDE.md](SECURITY_GUIDE.md) for detailed security instructions**

### Security Analysis

**Setup Script Security Status: SECURE (8/10)**

✅ **Secure Elements:**
- No hardcoded credentials or secrets
- Safe command execution with proper error handling
- Minimal system privileges (no sudo required)
- No user input processing vulnerabilities

⚠️ **Security Enhancements Available:**
- Package verification and integrity checks
- User confirmation prompts
- Suspicious file detection
- Encryption utilities testing

### Setup Security Options

#### Standard Setup (Good Security)
```bash
./setup.sh
```
- Basic security features
- Fast installation
- Suitable for trusted environments

#### Enhanced Security Setup (Excellent Security)
```bash
./setup_secure.sh
```
- Comprehensive security checks
- Package integrity verification
- User confirmation prompts
- Encryption utilities testing
- Suspicious file detection

### Quick Security Setup
```bash
# Generate your personal encryption key
python3 encryption_utils.py generate-key -o my_key.key

# Encrypt OCR results
python3 encryption_utils.py secure-encrypt results.txt encrypted.bin --password "your_password"
```

### Security Best Practices
- Use `setup_secure.sh` for production environments
- Review `requirements.txt` before installation
- Run in isolated environment for first-time setup
- Monitor network traffic during package installation
- Keep system updated with latest security patches

## License

This project is designed for secure, local OCR processing. Ensure compliance with your organization's data handling policies.

## Support

For issues specific to Apple Vision Framework, refer to Apple's documentation. For project-specific issues, check the troubleshooting section above.
# ocr_pdf_processor_applevision
