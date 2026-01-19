#!/bin/bash
# Setup script for Focus Mode CLI

set -e

echo "🎯 Focus Mode CLI - Setup"
echo "========================"
echo ""

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Found Python $PYTHON_VERSION"

# Check pip
echo ""
echo "Checking pip..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi
echo "✓ Found pip3"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Make script executable
echo ""
echo "Making script executable..."
chmod +x focus_mode.py
chmod +x test_runner.py
echo "✓ Scripts are now executable"

# Create alias (optional)
echo ""
read -p "Would you like to create a 'focus-mode' alias? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    SCRIPT_PATH=$(pwd)/focus_mode.py
    ALIAS_CMD="alias focus-mode='python3 $SCRIPT_PATH'"
    
    # Detect shell
    if [[ "$SHELL" == *"zsh"* ]]; then
        CONFIG_FILE="$HOME/.zshrc"
    elif [[ "$SHELL" == *"bash"* ]]; then
        CONFIG_FILE="$HOME/.bashrc"
    else
        CONFIG_FILE="$HOME/.profile"
    fi
    
    # Check if alias already exists
    if grep -q "alias focus-mode" "$CONFIG_FILE" 2>/dev/null; then
        echo "⚠ Alias already exists in $CONFIG_FILE"
    else
        echo "$ALIAS_CMD" >> "$CONFIG_FILE"
        echo "✓ Alias added to $CONFIG_FILE"
        echo "  Run 'source $CONFIG_FILE' or restart your terminal to use 'focus-mode' command"
    fi
fi

echo ""
echo "========================"
echo "✓ Setup complete!"
echo ""
echo "Usage:"
echo "  python3 focus_mode.py          # Start 25-minute focus mode"
echo "  python3 focus_mode.py -d 30    # Start 30-minute focus mode"
echo "  python3 focus_mode.py --help   # Show help"
echo ""
