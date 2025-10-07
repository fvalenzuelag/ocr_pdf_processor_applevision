#!/bin/bash
# Setup script for Apple Vision Framework OCR Project

echo "Apple Vision Framework OCR Project Setup"
echo "=========================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed. Please install Python 3.9+ first."
    exit 1
fi

echo "SUCCESS: Python 3 found: $(python3 --version)"

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "ERROR: This project requires macOS for Apple Vision Framework"
    exit 1
fi

echo "SUCCESS: macOS detected"

# Install dependencies
echo "Installing Python dependencies..."
python3 -m pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "SUCCESS: Dependencies installed successfully"
else
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Test installation
echo "Testing installation..."
python3 ocr_processor.py --help > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "SUCCESS: OCR processor working correctly"
else
    echo "ERROR: OCR processor test failed"
    exit 1
fi

echo ""
echo "SUCCESS: Setup completed successfully!"
echo ""
echo "Quick start:"
echo "  python3 ocr_processor.py your_document.pdf"
echo ""
echo "For more examples, run:"
echo "  python3 example_usage.py"
echo ""
echo "For detailed documentation, see:"
echo "  README.md"
