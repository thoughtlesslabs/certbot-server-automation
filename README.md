# Certbot Server Automation

**Automate Let's Encrypt SSL certificate generation for remote shared hosting servers**

Stop manually creating challenge files on your shared hosting! This tool fully automates Let's Encrypt SSL certificates for servers where you can't run certbot directly (NameCheap, Bluehost, GoDaddy, etc.).

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

---

## Why Use This?

If you're using shared hosting and want free SSL certificates from Let's Encrypt, you've probably struggled with:

- Manually creating `.well-known/acme-challenge/` directories
- Copying challenge files via FTP/SSH
- Timing issues with verification
- Forgetting to renew certificates

**This tool does it all automatically.** Just run one command.

---

## ✨ Features

- **🤖 Fully Automated** – No manual file operations
- **🎨 Beautiful Terminal UI** – Modern interface with vibrant green theme  
- **🔒 Secure** – SSH key authentication only, no stored passwords
- **🌍 Universal** – Works on any Unix-like system (Linux, macOS, BSD)
- **🐚 Shell Agnostic** – Works with bash, zsh, fish, or any shell
- **⚡ Smart Workflow** – Auto-detects certificates, knows when to renew
- **📊 Progress Indicators** – Real-time status updates and progress bars
- **🔄 Renewable** – Built-in cron support for automated renewal
- **📦 Lightweight** – Falls back gracefully without optional dependencies

---

## 🚀 Quick Start

### One-Line Install

```bash
curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
```

### Run It

```bash
certbot-server
```

**That's it!** The tool will:

1. Check if certbot is installed
2. Guide you through interactive setup on first run
3. Detect existing certificates
4. Offer to renew or generate new certificates

---

## 📋 Requirements

**Required:**

- Python 3.6+
- SSH access to your web server
- Certbot installed locally
- SSH key-based authentication configured

**Optional (for beautiful UI):**

- `rich` >= 13.7.0
- `questionary` >= 2.0.1
- `prompt-toolkit` >= 3.0.43

*Works without these, but you'll get a basic text interface instead of the colorful TUI.*

---

## 📦 Installation

### Method 1: One-Line Install (Recommended)

```bash
# Simple install
curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash

# Custom installation directory
CERTBOT_SERVER_INSTALL_DIR=/usr/local/bin curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
```

### Method 2: Package Managers

```bash
# Using pip (with beautiful UI)
pip install certbot-server-automation[tui]

# Using pip (basic interface)
pip install certbot-server-automation

# Using pipx (isolated environment)
pipx install certbot-server-automation[tui]
```

### Method 3: Manual Installation

```bash
git clone https://github.com/yourusername/certbot-server-automation.git
cd certbot-server-automation
./install.sh

# Optional: Install TUI dependencies
pip3 install -r requirements.txt
```

---

## 🎯 Usage

### Interactive Setup (First Run)

The first time you run `certbot-server`, you'll be guided through an interactive setup:

1. **SSH Configuration** – Enter your server details
2. **Domain Mapping** – Map domains to server directories
3. **Email** – For Let's Encrypt notifications

All settings are saved to `~/.config/certbot-server/config.json`

### Generating Certificates

```bash
# Run the automation
certbot-server

# or see a demo
certbot-server-demo
```

### What Happens

**First Run:**

- Checks for certbot
- Interactive setup wizard
- Generates certificates

**Subsequent Runs:**

- Detects existing certificates
- Asks if you want to renew
- Renews with one command

---

## ⚙️ Configuration

Configuration is stored in `~/.config/certbot-server/config.json`

**Example:**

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

---

## 🔄 Automated Renewal

Let's Encrypt certificates expire every 90 days. Set up automatic renewal:

### Using Cron

```bash
# Edit crontab
crontab -e

# Add this line to renew monthly on the 1st at 3 AM
0 3 1 * * /usr/local/bin/certbot-server >> ~/.local/log/certbot-renewal.log 2>&1
```

### Using the Included Script

```bash
# Add to crontab
0 3 1 * * /path/to/certbot-server-automation/certbot_renew.sh
```

The `--keep-until-expiring` flag ensures certbot only renews certificates close to expiration.

---

## 🏗️ How It Works

1. **Configuration Setup** – Stores SSH details and domain mappings
2. **Pre-Cleanup** – Removes old challenge files
3. **Certbot Execution** – Runs with `--manual` and HTTP challenges
4. **Authentication Hook**:
   - Receives domain, token, and validation from certbot
   - Connects via SSH
   - Creates `.well-known/acme-challenge/` directory
   - Uploads challenge file
   - Verifies upload success
5. **Challenge Validation** – Let's Encrypt verifies the files
6. **Cleanup Hook** – Removes challenge files
7. **Certificate Generation** – Certbot saves certificates to `/etc/letsencrypt/live/`

---

## 🔧 Troubleshooting

### SSH Connection Issues

**Problem:** "Permission denied" or password prompts

**Solution:** Ensure SSH key authentication is working:

```bash
# Copy your public key to the server
ssh-copy-id -i ~/.ssh/id_rsa.pub -p YOUR_PORT user@your-server.com

# Test the connection
ssh -i ~/.ssh/id_rsa -p YOUR_PORT user@your-server.com
```

### Configuration Not Found

**Problem:** "Configuration not found" error

**Solution:**

```bash
certbot-server setup
```

### Challenge File Upload Fails

**Problem:** Hook reports upload failure

**Solution:**

1. Verify SSH connection works manually
2. Check server directory permissions
3. Ensure write access to web directories
4. Verify SSH key path in config

### Certbot Not Found

**Problem:** "certbot: command not found"

**Solution:** Install certbot:

- **macOS:** `brew install certbot`
- **Ubuntu/Debian:** `sudo apt install certbot`
- **CentOS/RHEL:** `sudo yum install certbot`
- **Other:** See <https://certbot.eff.org/instructions>

### TUI Dependencies Missing

**Problem:** "Interactive menu requires TUI dependencies"

**Solution:**

```bash
pip3 install -r requirements.txt
```

The tool still works without these, but you'll get a basic interface.

---

## 🔒 Security

- **SSH Keys:** Uses key-based authentication only
- **Configuration:** Stored with `0600` permissions (user-only access)
- **No Credentials:** No passwords or API keys stored
- **Challenge Files:** Automatically cleaned up after validation
- **Open Source:** Fully auditable code

---

## 📂 Project Structure

```
certbot-server-automation/
├── certbot-server              # Main CLI tool
├── config_manager.py           # Configuration management
├── tui_components.py           # Beautiful TUI components
├── certbot_auth_hook.py        # Authentication hook
├── certbot_cleanup_hook.py     # Cleanup hook
├── certbot_renew.sh            # Renewal script for cron
├── demo.py                     # Demo mode
├── install                     # One-line installer
├── install.sh                  # Legacy installer
├── setup.py                    # Python package setup
├── requirements.txt            # Optional TUI dependencies
└── README.md                   # This file
```

---

## 💡 Use Cases

Perfect for:

- **Shared hosting** (NameCheap, Bluehost, GoDaddy, etc.)
- **Remote servers** where you can't install certbot
- **Multiple domains** on the same server
- **Subdomain hosting** with different directories
- **Automated certificate renewal** for remote servers

---

## 🤝 Contributing

Contributions are welcome! Please:

- Report bugs via GitHub Issues
- Submit pull requests for bug fixes
- Propose new features via discussions

---

## 📝 License

MIT License - See [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

- [Let's Encrypt](https://letsencrypt.org/) – Free SSL certificates for everyone
- [Certbot](https://certbot.eff.org/) – Easy-to-use ACME client
- [Rich](https://rich.readthedocs.io/) – Beautiful terminal formatting
- [Questionary](https://questionary.readthedocs.io/) – Interactive prompts

---

## 📚 Additional Resources

- [Let's Encrypt Documentation](https://letsencrypt.org/docs/)
- [Certbot Documentation](https://eff-certbot.readthedocs.io/)
- [ACME Challenge Types](https://letsencrypt.org/docs/challenge-types/)

---

**Made with ❤️ for the open source community**
