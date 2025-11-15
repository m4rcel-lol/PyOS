#!/bin/bash

echo ""
echo "===================================="
echo "Git Repository Initialization"
echo "===================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed!"
    echo ""
    echo "Please install Git:"
    echo "  Ubuntu/Debian: sudo apt install git"
    echo "  macOS: brew install git"
    echo "  Or download from: https://git-scm.com/downloads"
    echo ""
    exit 1
fi

echo "Step 1: Initializing Git repository..."
git init
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to initialize repository"
    exit 1
fi
echo "✓ OK!"
echo ""

echo "Step 2: Adding all files..."
git add .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to add files"
    exit 1
fi
echo "✓ OK!"
echo ""

echo "Step 3: Creating initial commit..."
git commit -m "Initial commit: PyOS v1.0 - Complete Python Operating System Simulator"
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create commit"
    exit 1
fi
echo "✓ OK!"
echo ""

echo "===================================="
echo "Git repository initialized!"
echo "===================================="
echo ""
echo "Next steps:"
echo "1. Create a repository on GitHub: https://github.com/new"
echo "2. Run these commands (replace YOUR_USERNAME):"
echo ""
echo "   git remote add origin https://github.com/YOUR_USERNAME/PyOS.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "Or see GITHUB_UPLOAD.md for detailed instructions"
echo ""
