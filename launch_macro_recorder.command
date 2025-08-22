#!/bin/bash

# Macro Recorder Launcher for macOS
# Double-click this file to launch the macro recorder

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Change to the script directory
cd "$SCRIPT_DIR"

echo "🎯 Launching Macro Recorder..."
echo "Directory: $SCRIPT_DIR"
echo ""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.7 or higher from https://python.org"
    echo ""
    echo "Press any key to exit..."
    read -n 1
    exit 1
fi

# Check if required files exist
if [ ! -f "macro_recorder.py" ]; then
    echo "❌ macro_recorder.py not found!"
    echo "Please ensure all files are in the same directory as this launcher."
    echo ""
    echo "Press any key to exit..."
    read -n 1
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import pynput, pyautogui" 2>/dev/null; then
    echo "⚠️  Dependencies not found. Installing..."
    if [ -f "requirements.txt" ]; then
        pip3 install -r requirements.txt
        if [ $? -ne 0 ]; then
            echo "❌ Failed to install dependencies!"
            echo "Please run the install script first: ./install_macos.sh"
            echo ""
            echo "Press any key to exit..."
            read -n 1
            exit 1
        fi
    else
        echo "❌ requirements.txt not found!"
        echo "Please ensure all files are present."
        echo ""
        echo "Press any key to exit..."
        read -n 1
        exit 1
    fi
fi

echo "✅ Dependencies found"
echo "🚀 Starting Macro Recorder..."
echo ""

# Launch the application
python3 macro_recorder.py

# Keep terminal open if there's an error
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Application exited with an error."
    echo "Check the error messages above for details."
    echo ""
    echo "Press any key to exit..."
    read -n 1
fi