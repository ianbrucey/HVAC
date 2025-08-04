#!/bin/bash

# Setup and Run PDF Conversion Script
# This script installs dependencies and runs the PDF conversion

echo "Setting up PDF conversion environment..."

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not installed."
    exit 1
fi

# Install required packages
echo "Installing required Python packages..."
pip3 install -r requirements.txt

# Check if installation was successful
if [ $? -eq 0 ]; then
    echo "Dependencies installed successfully."
else
    echo "Error installing dependencies. Please check your Python/pip installation."
    exit 1
fi

# Run the conversion script
echo "Running PDF conversion..."
python3 convert_proposals_to_pdf.py

echo "PDF conversion process completed."
