#!/bin/bash

# Installation script for Indian Stock Analyzer
# Supports macOS, Linux, and Windows (via Git Bash)

echo "=========================================="
echo "Indian Stock Analyzer - Installation"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+' || python --version 2>&1 | grep -oP '\d+\.\d+')

if [ -z "$python_version" ]; then
    echo "❌ Python not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python $python_version found"
echo ""

# Create virtual environment (optional but recommended)
read -p "Create virtual environment? (recommended) [Y/n]: " create_venv
create_venv=${create_venv:-Y}

if [[ $create_venv =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv || python -m venv venv
    
    # Activate virtual environment
    if [ -f "venv/bin/activate" ]; then
        source venv/bin/activate
        echo "✓ Virtual environment created and activated"
    elif [ -f "venv/Scripts/activate" ]; then
        source venv/Scripts/activate
        echo "✓ Virtual environment created and activated"
    fi
    echo ""
fi

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip
echo ""

# Install TA-Lib (system dependency)
echo "Checking for TA-Lib..."
if command -v brew &> /dev/null; then
    read -p "Install TA-Lib via Homebrew? (macOS) [Y/n]: " install_talib
    install_talib=${install_talib:-Y}
    if [[ $install_talib =~ ^[Yy]$ ]]; then
        echo "Installing TA-Lib..."
        brew install ta-lib
    fi
elif command -v apt-get &> /dev/null; then
    echo "Detected Debian/Ubuntu system"
    echo "To install TA-Lib, run: sudo apt-get install ta-lib"
    echo "You may need to do this manually with sudo privileges"
fi
echo ""

# Install Python packages
echo "Installing Python packages..."
echo "This may take several minutes..."
echo ""

# Try to install all packages
pip install -r requirements.txt

# Check if installation was successful
if [ $? -eq 0 ]; then
    echo ""
    echo "✓ All packages installed successfully!"
else
    echo ""
    echo "⚠️  Some packages failed to install"
    echo "Trying to install without TA-Lib..."
    
    # Create temporary requirements without ta-lib
    grep -v "ta-lib" requirements.txt > requirements_temp.txt
    pip install -r requirements_temp.txt
    rm requirements_temp.txt
    
    echo ""
    echo "⚠️  TA-Lib was skipped. The app will work with limited functionality."
    echo "To install TA-Lib later, see: https://github.com/mrjbq7/ta-lib"
fi

echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created. You can add API keys later."
    echo ""
fi

# Run setup test
echo "Running setup test..."
python test_setup.py

echo ""
echo "=========================================="
echo "Installation Complete!"
echo "=========================================="
echo ""
echo "To start the application:"
echo "  streamlit run app.py"
echo ""
echo "For command-line analysis:"
echo "  python run_analysis.py"
echo ""
echo "See QUICKSTART.md for next steps!"
echo ""
