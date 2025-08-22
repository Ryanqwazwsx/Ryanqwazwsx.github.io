#!/bin/bash

# Macro Recorder Installation Script for macOS
# This script will install Python dependencies and set up the macro recorder

echo "🎯 Macro Recorder - macOS Installation Script"
echo "=============================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.7 or higher from https://python.org"
    echo "Or use Homebrew: brew install python3"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python $PYTHON_VERSION found"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed!"
    echo "Please install pip3 or upgrade Python"
    exit 1
fi

echo "✅ pip3 found"

# Install dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    echo "Try running: pip3 install -r requirements.txt manually"
    exit 1
fi

# Check if accessibility permissions are needed
echo ""
echo "🔐 Checking accessibility permissions..."

# Check if Terminal has accessibility access
if ! python3 -c "
import subprocess
import sys

try:
    result = subprocess.run(['osascript', '-e', 'tell application \"System Events\" to keystroke \"a\"'], 
                          capture_output=True, timeout=5)
    if result.returncode == 0:
        print('✅ Terminal has accessibility access')
    else:
        print('❌ Terminal needs accessibility permissions')
        print('Please follow the instructions below')
except:
    print('❌ Could not check accessibility permissions')
    print('Please follow the instructions below')
" 2>/dev/null; then
    echo "❌ Could not check accessibility permissions"
fi

echo ""
echo "📋 Next Steps:"
echo "==============="
echo ""
echo "1. Grant Accessibility Permissions:"
echo "   • Go to System Preferences → Security & Privacy → Privacy"
echo "   • Select 'Accessibility' from the left sidebar"
echo "   • Click the lock icon and enter your password"
echo "   • Click '+' and add Terminal (or your Python application)"
echo "   • Make sure the checkbox is checked"
echo ""
echo "2. Run the application:"
echo "   python3 macro_recorder.py"
echo ""
echo "3. If you get permission errors, try:"
echo "   sudo python3 macro_recorder.py"
echo ""
echo "🎉 Installation complete! Follow the steps above to get started."
echo ""
echo "For help, see the README.md file or run:"
echo "python3 macro_recorder.py --help"