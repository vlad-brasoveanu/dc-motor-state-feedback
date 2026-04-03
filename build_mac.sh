#!/bin/bash
# Build script for macOS
# Creates a standalone .app bundle for macOS

set -e

echo "================================"
echo "Building Motor DC UI for macOS"
echo "================================"

# Activate virtual environment
source .venv/bin/activate

# Clean previous builds
rm -rf build dist *.spec

# Build for macOS
echo "Building macOS executable..."
pyinstaller \
    --onedir \
    --windowed \
    --name "MotorDC_UI" \
    --icon=None \
    --hidden-import=scipy \
    --hidden-import=scipy.linalg \
    --hidden-import=scipy.signal \
    --hidden-import=numpy \
    --hidden-import=matplotlib \
    --hidden-import=matplotlib.backends.backend_qt5agg \
    --hidden-import=matplotlib.figure \
    --hidden-import=PyQt5.QtCore \
    --hidden-import=PyQt5.QtGui \
    --hidden-import=PyQt5.QtWidgets \
    motor_dc_ui.py

echo ""
echo "================================"
echo "✓ Build complete!"
echo "================================"
echo ""
echo "Executable location:"
echo "  dist/MotorDC_UI.app"
echo ""
echo "To run the app:"
echo "  ./dist/MotorDC_UI.app/Contents/MacOS/MotorDC_UI"
echo ""
