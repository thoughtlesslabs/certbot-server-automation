# Quick Start Guide

## 🎨 New! Beautiful Terminal Interface

This tool now features a modern, interactive terminal UI with:
- Colorful menus and progress bars
- Input validation and helpful prompts
- Visual configuration displays
- Real-time status updates

## Quick Setup

### 1. Install Dependencies (Optional but Recommended)

For the beautiful TUI experience:

```bash
pip3 install -r requirements.txt
```

### 2. Run the Setup Wizard

Use the interactive menu for the best experience:

```bash
./certbot-server menu
```

Or run setup directly:

```bash
./certbot-server setup
```

### 3. Enter Your Settings

The setup wizard will guide you through an interactive configuration process:

```
SSH hostname or IP address: your-server.com
SSH port (default 22): 22
SSH username: yourusername
SSH key file: ~/.ssh/id_rsa  (or press Enter for default)
```

### 4. Enter Your Domains

```
Enter domain name: example.com
Server directory for example.com: public_html

Enter domain name: www.example.com
Server directory for www.example.com: public_html

Enter domain name: blog.example.com
Server directory for blog.example.com: blog

Enter domain name: (press Enter to finish)
```

### 5. Enter Your Email

```
Email address for Let's Encrypt notifications: your-email@example.com
```

## Done

Your configuration will be saved to `~/.config/certbot-server/config.json`

## Test Your Setup

```bash
# Test SSH connection
ssh -i ~/.ssh/id_rsa -p 22 yourusername@your-server.com

# View your configuration
./certbot-server config

# Run certificate generation
./certbot-server
```

## Set Up Automated Renewal

Add to your crontab:

```bash
crontab -e
```

Add this line to renew every 2 months on the 1st at 3 AM:

```
0 3 1 */2 * /path/to/certbot-server-automation/certbot-server renew >> ~/.local/log/certbot-renewal.log 2>&1
```

Or use the included renewal script:

```
0 3 1 */2 * /path/to/certbot-server-automation/certbot_renew.sh
```

## Share With Others

The tool is now completely shell-agnostic and shareable! Just:

1. Remove your personal `~/.config/certbot-server/config.json` file
2. Push to GitHub
3. Others can clone and run `./install.sh` then `certbot-server setup`

No more hardcoded credentials or shell-specific dependencies!
