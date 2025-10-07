# Certbot Server Automation

**Automate Let's Encrypt SSL certificate generation for remote shared hosting servers**

This tool automates the tedious process of manually creating challenge files on remote servers when using certbot's manual HTTP challenge method. Perfect for shared hosting environments (NameCheap, Bluehost, GoDaddy, etc.) where you can't run certbot directly on the server.

## ✨ Features

- **🤖 Fully Automated** - No manual file creation or copying
- **🔒 Secure** - Uses SSH key authentication
- **🌍 Universal** - Works on any Unix-like system (Linux, macOS, BSD)
- **🐚 Shell Agnostic** - Works with bash, zsh, fish, or any shell
- **⚙️ Configurable** - Simple interactive setup
- **🔄 Renewable** - Built-in support for automated renewal via cron
- **📦 Self-Contained** - No external dependencies except Python 3 and SSH

## 📋 Requirements

- Python 3.6+
- SSH access to your web server
- Certbot installed locally
- SSH key-based authentication configured

## 🚀 Quick Start

### 1. Install

```bash
git clone https://github.com/yourusername/certbot-server-automation.git
cd certbot-server-automation
./install.sh
```

### 2. Configure

```bash
certbot-server setup
```

You'll be prompted for:

- SSH connection details (host, port, username, key path)
- Domain names and their server directories
- Email address for Let's Encrypt notifications

### 3. Generate Certificates

```bash
certbot-server
```

That's it! The tool will automatically:

1. Clean up any old challenge files
2. Run certbot with automated hooks
3. Upload challenge files to your server
4. Verify the challenges
5. Generate your certificates
6. Clean up challenge files

## 📖 Usage

```bash
# Generate or renew certificates
certbot-server
certbot-server run
certbot-server renew

# Show current configuration
certbot-server config

# Reconfigure settings
certbot-server setup

# Clean up challenge files on server
certbot-server clean

# Show current challenge files
certbot-server show

# Get help
certbot-server help
```

## ⚙️ Configuration

Configuration is stored in `~/.config/certbot-server/config.json`

Example configuration:

```json
{
  "ssh_host": "162.254.39.144",
  "ssh_port": 21098,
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
certbot-automation/
├── certbot-server              # Main CLI tool
├── config_manager.py          # Configuration management
├── certbot_auth_hook.py       # Authentication hook for certbot
├── certbot_cleanup_hook.py    # Cleanup hook for certbot
├── certbot_renew.sh           # Automated renewal script
├── install.sh                 # Installation script
└── README.md                  # This file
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
