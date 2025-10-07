#!/bin/bash
# Universal Installation Script for Certbot Server Automation
# Works on any Unix-like system (Linux, macOS, BSD, etc.)

set -e

echo "🔧 Certbot Server Automation - Installation"
echo "==========================================="
echo ""

# Detect script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo "Installation directory: $SCRIPT_DIR"
echo ""

# Check for Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not found"
    echo "Please install Python 3 and try again"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python 3 found: $PYTHON_VERSION"

# Check for certbot
if ! command -v certbot &> /dev/null; then
    echo "⚠️  Certbot not found"
    echo "You'll need to install certbot to use this tool"
    echo "Visit: https://certbot.eff.org/instructions"
    echo ""
fi

# Check for ssh
if ! command -v ssh &> /dev/null; then
    echo "❌ SSH is required but not found"
    exit 1
fi

echo "✅ SSH found"

# Determine install location
if [ -w "/usr/local/bin" ]; then
    INSTALL_DIR="/usr/local/bin"
elif [ -w "$HOME/.local/bin" ]; then
    INSTALL_DIR="$HOME/.local/bin"
    mkdir -p "$INSTALL_DIR"
else
    INSTALL_DIR="$HOME/bin"
    mkdir -p "$INSTALL_DIR"
fi

echo ""
echo "Installation location: $INSTALL_DIR"

# Create symlink
if [ -L "$INSTALL_DIR/certbot-server" ]; then
    rm "$INSTALL_DIR/certbot-server"
fi

ln -s "$SCRIPT_DIR/certbot-server" "$INSTALL_DIR/certbot-server"

echo "✅ Created symlink: $INSTALL_DIR/certbot-server"

# Check if install dir is in PATH
if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
    echo ""
    echo "⚠️  Warning: $INSTALL_DIR is not in your PATH"
    echo ""
    echo "Add this to your shell configuration file:"
    echo ""
    
    # Detect shell
    if [ -n "$BASH_VERSION" ]; then
        echo "  # For Bash (~/.bashrc or ~/.bash_profile):"
        echo "  export PATH=\"\$PATH:$INSTALL_DIR\""
    elif [ -n "$ZSH_VERSION" ]; then
        echo "  # For Zsh (~/.zshrc):"
        echo "  export PATH=\"\$PATH:$INSTALL_DIR\""
    else
        echo "  export PATH=\"\$PATH:$INSTALL_DIR\""
    fi
    
    echo ""
fi

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Next steps:"
echo "  1. Run 'certbot-server setup' to configure your settings"
echo "  2. Run 'certbot-server' to generate certificates"
echo ""
echo "For help: certbot-server help"

