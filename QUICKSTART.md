# Quick Start Guide

Get up and running with Certbot Server Automation in minutes.

---

## 🎨 Modern Terminal Interface

This tool features a beautiful, interactive terminal UI with:

- Vibrant green color scheme
- Progress bars and status indicators
- Input validation with helpful prompts
- Visual configuration displays
- Real-time updates

---

## ⚡ Installation

### One-Line Install (Recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/yourusername/certbot-server-automation/main/install | bash
```

### Install TUI Dependencies (Optional)

For the beautiful interface:

```bash
pip3 install -r requirements.txt
```

*Without these dependencies, the tool works but uses a basic text interface.*

---

## 🚀 First Run

Simply run:

```bash
certbot-server
```

The tool will automatically:

1. Check if certbot is installed
2. Guide you through interactive setup
3. Save your configuration
4. Generate your SSL certificates

---

## ⚙️ Configuration Steps

When you run `certbot-server` for the first time, you'll be asked for:

### 1. SSH Connection Details

```
SSH hostname or IP address: your-server.com
SSH port (default 22): 22
SSH username: yourusername
SSH key path: ~/.ssh/id_rsa
```

### 2. Domain Mappings

Map each domain to its server directory:

```
Domain: example.com
Server directory: public_html

Domain: www.example.com  
Server directory: public_html

Domain: blog.example.com
Server directory: blog
```

Press Enter when done adding domains.

### 3. Email Address

```
Email for Let's Encrypt notifications: your-email@example.com
```

### 4. Review & Confirm

The tool will display a summary of your configuration. Confirm to save.

---

## 💾 Configuration Storage

Your settings are saved to:

```
~/.config/certbot-server/config.json
```

You can edit this file directly or run `certbot-server setup` to reconfigure.

---

## 🔍 Testing Your Setup

### Test SSH Connection

```bash
ssh -i ~/.ssh/id_rsa -p 22 yourusername@your-server.com
```

If this works, certbot-server will work too!

### View Configuration

```bash
certbot-server config
```

### Run Demo Mode

See the full workflow without real credentials:

```bash
certbot-server-demo
```

---

## 🔄 Setting Up Auto-Renewal

Let's Encrypt certificates expire every 90 days. Automate renewal with cron:

```bash
# Edit your crontab
crontab -e

# Add this line to renew monthly on the 1st at 3 AM
0 3 1 * * /usr/local/bin/certbot-server >> ~/.local/log/certbot-renewal.log 2>&1
```

Or use the included script:

```bash
0 3 1 * * /path/to/certbot-server-automation/certbot_renew.sh
```

---

## 🎯 Next Steps

**Subsequent runs** are even simpler:

```bash
certbot-server
```

The tool will:

- Detect existing certificates
- Ask if you want to renew them
- Renew with one confirmation

---

## 📚 Common Commands

```bash
certbot-server              # Main command - setup or renew
certbot-server config       # View current configuration  
certbot-server setup        # Reconfigure settings
certbot-server-demo         # See a demonstration
```

---

## 🆘 Need Help?

- **Documentation:** See README.md for full details
- **Issues:** Check [Troubleshooting section](README.md#troubleshooting) in README
- **GitHub:** Report bugs at <https://github.com/yourusername/certbot-server-automation/issues>

---

**You're all set! Enjoy automated SSL certificates! 🎉**
