#!/bin/bash
# Setup script for AI-Based Invisible Cloak on Ubuntu

echo "=== AI-Based Invisible Cloak Setup ==="
echo ""

# Install system dependencies
echo "Step 1: Installing system dependencies..."
sudo apt update
sudo apt install -y python3 python3-pip python3-venv libgl1 libglib2.0-0

# Create virtual environment
echo ""
echo "Step 2: Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo ""
echo "Step 3: Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Step 4: Upgrading pip..."
pip install --upgrade pip

# Install Python dependencies
echo ""
echo "Step 5: Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To run the application:"
echo "  ./run.sh"
echo ""
echo "Or manually:"
echo "  source venv/bin/activate"
echo "  python src/main.py"
echo ""
echo "Press 'q' to quit the application when running."
