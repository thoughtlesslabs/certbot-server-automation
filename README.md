# Certbot Server Automation

**Automate Let's Encrypt SSL certificate generation for remote shared hosting servers**

This tool automates the tedious process of manually creating challenge files on remote servers when using certbot's manual HTTP challenge method. Perfect for shared hosting environments (NameCheap, Bluehost, GoDaddy, etc.) where you can't run certbot directly on the server.

## ✨ Features

- **🤖 Fully Automated** - No manual file creation or copying
- **🔒 Secure** - Uses SSH key authentication
- **🎨 Beautiful TUI** - Modern, colorful terminal interface with interactive menus
- **🌍 Universal** - Works on any Unix-like system (Linux, macOS, BSD)
- **🐚 Shell Agnostic** - Works with bash, zsh, fish, or any shell
- **⚙️ Configurable** - Interactive setup wizard with validation
- **📊 Progress Indicators** - Real-time progress bars and status updates
- **🔄 Renewable** - Built-in support for automated renewal via cron
- **📦 Lightweight** - Minimal dependencies, fallback to basic mode available

## 📋 Requirements

- Python 3.6+
- SSH access to your web server
- Certbot installed locally
- SSH key-based authentication configured

**Optional (for beautiful TUI):**

- rich >= 13.7.0
- questionary >= 2.0.1
- prompt-toolkit >= 3.0.43

*The tool works without these dependencies but falls back to a basic text interface.*

## 🚀 Quick Start

### One-Line Install

```bash
# YOLO
curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
```

### Alternative Installation Methods

```bash
# Using pip/pipx (recommended for Python users)
pip install certbot-server-automation[tui]
# or without TUI dependencies
pip install certbot-server-automation

# Using pipx (isolated environment)
pipx install certbot-server-automation[tui]

# Manual installation
git clone https://github.com/yourusername/certbot-server-automation.git
cd certbot-server-automation
./install.sh

# Optional: Install TUI dependencies for beautiful interface
pip3 install -r requirements.txt
```

### 2. Run It

```bash
certbot-server
```

**That's it!** The tool is smart and will:

1. ✅ Check if certbot is installed (help you install if needed)
2. 🔧 Guide you through setup on first run
3. 🔍 Check if certificates already exist
4. 🔄 Offer to renew existing certificates, or
5. ⚡ Generate new certificates if needed

**Every subsequent run** will simply ask if you want to renew your certificates.

### What It Does Automatically

- Clean up any old challenge files
- Run certbot with automated hooks
- Upload challenge files to your server
- Verify the challenges
- Generate your certificates
- Clean up challenge files

## 📖 Usage

**Just run it!**

```bash
certbot-server
```

The tool intelligently handles everything:

**First Run:**

- Checks for certbot installation
- Guides you through interactive setup
- Generates your certificates

**Subsequent Runs:**

- Detects existing certificates
- Asks if you want to renew
- Renews with one command

### 🎨 Beautiful Interface

When you install the optional dependencies (`pip3 install -r requirements.txt`), you get:

- 🎨 Vibrant green color theme
- 📊 Progress indicators and status updates
- ✨ Clean ASCII art banner
- ✓ Input validation with helpful prompts
- 📋 Beautiful tables and panels
- ⚡ Smooth interactive experience

**Without the dependencies?** No problem! It falls back to a clean text interface.

## ⚙️ Configuration

Configuration is stored in `~/.config/certbot-server/config.json`

Example configuration:

```json
{
  "ssh_host": "your-server.com",
  "ssh_port": 22,
  "ssh_user": "yourusername",
  "ssh_key": "~/.ssh/id_rsa",
  "domains": [
    "example.com",
    "www.example.com",
    "blog.example.com"
  ],
  "domain_directory_map": {
    "example.com": "public_html",
    "www.example.com": "public_html",
    "blog.example.com": "blog"
  },
  "email": "you@example.com"
}
```

You can edit this file directly or run `certbot-server setup` to reconfigure.

## 🔄 Automated Renewal

Let's Encrypt certificates expire every 90 days. Set up automatic renewal with cron:

### Option 1: Use the included renewal script

```bash
# Edit your crontab
crontab -e

# Add this line to run renewal every month
0 3 1 * * /path/to/certbot-automation/certbot_renew.sh
```

### Option 2: Use certbot-server directly

```bash
# Add this line to run renewal every month
0 3 1 * * /usr/local/bin/certbot-server renew >> ~/.local/log/certbot-renewal.log 2>&1
```

The `--keep-until-expiring` flag ensures certbot only renews certificates that are close to expiration.

## 🏗️ How It Works

1. **Configuration Setup**: First-time setup stores your SSH connection details and domain mappings
2. **Pre-Cleanup**: Removes any old challenge files from previous runs
3. **Certbot Execution**: Runs certbot with `--manual` and `--preferred-challenges=http`
4. **Authentication Hook**: When certbot needs a challenge file:
   - Hook script receives domain, token, and validation string from certbot
   - Connects to your server via SSH
   - Creates `.well-known/acme-challenge/` directory structure
   - Uploads the challenge file
   - Verifies the upload was successful
5. **Challenge Validation**: Let's Encrypt verifies the challenge files
6. **Cleanup Hook**: After validation, removes challenge files from server
7. **Certificate Generation**: Certbot generates and saves your certificates

## 📂 Directory Structure

```
certbot-server-automation/
├── certbot-server              # Main CLI tool
├── config_manager.py          # Configuration management
├── tui_components.py          # Beautiful TUI components
├── certbot_auth_hook.py       # Authentication hook for certbot
├── certbot_cleanup_hook.py    # Cleanup hook for certbot
├── certbot_renew.sh           # Automated renewal script
├── demo.py                    # Demo mode for testing
├── install                    # One-line install script
├── install.sh                 # Legacy install script
├── setup.py                   # Python package setup
├── requirements.txt           # Python dependencies (optional)
└── README.md                  # This file
```

### Installation Directory

The install script respects the following priority order:

1. `$CERTBOT_SERVER_INSTALL_DIR` - Custom installation directory
2. `$XDG_BIN_DIR` - XDG Base Directory compliant path
3. `$HOME/.local/bin` - Standard user binary directory
4. `$HOME/bin` - Alternative user binary directory

```bash
# Examples
CERTBOT_SERVER_INSTALL_DIR=/usr/local/bin curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
XDG_BIN_DIR=$HOME/.local/bin curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
```

## 🔧 Troubleshooting

### SSH Connection Issues

**Problem**: "Permission denied" or password prompts

**Solution**: Ensure SSH key authentication is set up:

```bash
# Copy your public key to the server
ssh-copy-id -i ~/.ssh/id_rsa.pub -p YOUR_PORT user@your-server.com

# Test the connection
ssh -i ~/.ssh/id_rsa -p YOUR_PORT user@your-server.com
```

### Configuration Not Found

**Problem**: "Configuration not found" error

**Solution**: Run the setup wizard:

```bash
certbot-server setup
```

### Challenge File Upload Fails

**Problem**: Hook reports upload failure

**Solution**:

1. Verify SSH connection: `ssh -i ~/.ssh/id_rsa -p PORT user@host`
2. Check server directory permissions
3. Ensure you have write access to the web directories
4. Check SSH key path in config is correct

### Certbot Not Found

**Problem**: "certbot: command not found"

**Solution**: Install certbot:

- **Ubuntu/Debian**: `sudo apt install certbot`
- **CentOS/RHEL**: `sudo yum install certbot`
- **macOS**: `brew install certbot`
- **Other**: See <https://certbot.eff.org/instructions>

### TUI Dependencies Missing

**Problem**: "Interactive menu requires TUI dependencies"

**Solution**: Install the optional TUI packages:

```bash
pip3 install -r requirements.txt
```

The tool will still work without these dependencies, but you'll get a basic text interface instead of the beautiful TUI.

## 🔒 Security Considerations

- **SSH Keys**: Uses SSH key authentication (no passwords stored)
- **Configuration**: Stored with 0600 permissions (user-only access)
- **Challenge Files**: Automatically cleaned up after validation
- **Sudo**: Only required for certbot execution (to write to /etc/letsencrypt/)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📝 License

MIT License - feel free to use and modify as needed

## 🙏 Acknowledgments

- [Let's Encrypt](https://letsencrypt.org/) - Free SSL certificates for everyone
- [Certbot](https://certbot.eff.org/) - Easy-to-use ACME client
- All contributors and users of this tool

## 💡 Use Cases

Perfect for:

- **Shared hosting** accounts (NameCheap, Bluehost, GoDaddy, etc.)
- **Remote servers** where you can't install certbot
- **Multiple domains** on the same server
- **Subdomain hosting** with different directory structures
- **Automated certificate renewal** for remote servers

## 📚 Additional Resources

- [Let's Encrypt Documentation](https://letsencrypt.org/docs/)
- [Certbot Documentation](https://eff-certbot.readthedocs.io/)
- [ACME Challenge Types](https://letsencrypt.org/docs/challenge-types/)

---

**Made with ❤️ for the open source community**
