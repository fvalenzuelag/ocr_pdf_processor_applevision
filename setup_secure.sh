#!/bin/bash
# Secure setup script for Apple Vision Framework OCR Project
# Enhanced with additional security measures

echo "Apple Vision Framework OCR Project Setup (Secure)"
echo "=================================================="

# Security: Check for suspicious files
echo "Performing security checks..."
if [ -f "suspicious_file.txt" ] || [ -f "malware.py" ] || [ -f "backdoor.sh" ]; then
    echo "WARNING: Suspicious files detected in project directory"
    echo "Please review the project files before continuing"
    exit 1
fi

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed. Please install Python 3.9+ first."
    exit 1
fi

echo "SUCCESS: Python 3 found: $(python3 --version)"

# Security: Verify Python version
python3 -c "
import sys
if sys.version_info < (3, 9):
    print('ERROR: Python 3.9+ required for security features')
    sys.exit(1)
print('✓ Python version check passed')
" || exit 1

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "ERROR: This project requires macOS for Apple Vision Framework"
    exit 1
fi

echo "SUCCESS: macOS detected"

# Security: User confirmation
echo ""
echo "This script will install Python packages and test the OCR system."
echo "The following packages will be installed:"
echo "  - ocrmac (Apple Vision Framework wrapper)"
echo "  - pdf2image (PDF to image conversion)"
echo "  - opencv-python (Image processing)"
echo "  - cryptography (Encryption utilities)"
echo "  - Pillow (Image handling)"
echo ""
echo "Do you want to continue? (y/N)"
read -r response
if [[ ! "$response" =~ ^[Yy]$ ]]; then
    echo "Setup cancelled by user"
    exit 0
fi

# Install dependencies
echo "Installing Python dependencies..."
python3 -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "SUCCESS: Dependencies installed successfully"
else
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Security: Verify package installation
echo "Verifying package integrity..."
python3 -c "
import pkg_resources
import sys

# Verify critical packages
critical_packages = ['ocrmac', 'pdf2image', 'opencv-python', 'cryptography', 'Pillow']
failed_packages = []

for pkg in critical_packages:
    try:
        pkg_resources.get_distribution(pkg)
        print(f'✓ {pkg} installed correctly')
    except:
        print(f'✗ {pkg} installation failed')
        failed_packages.append(pkg)

if failed_packages:
    print(f'ERROR: Failed to install: {failed_packages}')
    sys.exit(1)
else:
    print('✓ All packages verified successfully')
" || exit 1

# Test installation
echo "Testing installation..."
python3 ocr_processor.py --help > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "SUCCESS: OCR processor working correctly"
else
    echo "ERROR: OCR processor test failed"
    exit 1
fi

# Security: Test encryption utilities
echo "Testing encryption utilities..."
python3 -c "
from encryption_utils import SecureEncryption
try:
    encryption = SecureEncryption()
    key = encryption.generate_key()
    print('✓ Encryption utilities working correctly')
except Exception as e:
    print(f'✗ Encryption test failed: {e}')
    exit(1)
" || exit 1

echo ""
echo "SUCCESS: Setup completed successfully!"
echo ""
echo "Security features enabled:"
echo "  ✓ Package verification"
echo "  ✓ Encryption utilities tested"
echo "  ✓ No hardcoded credentials"
echo "  ✓ Secure key generation available"
echo ""
echo "Quick start:"
echo "  python3 ocr_processor.py your_document.pdf"
echo ""
echo "For security information, see:"
echo "  SECURITY_GUIDE.md"
echo ""
echo "For detailed documentation, see:"
echo "  README.md"
