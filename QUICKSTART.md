# Setting Up Your Configuration

## Quick Setup for Your Current Setup

Since you already have your NameCheap server configured with SSH keys, here's how to migrate to the new shell-agnostic version:

### 1. Run the Setup Wizard

```bash
./certbot-server setup
```

### 2. Enter Your Settings

When prompted, enter these values based on your current setup:

```
SSH hostname or IP address: 162.254.39.144
SSH port (default 22): 21098
SSH username: thoupnrm
SSH key file: ~/.ssh/id_rsa  (or press Enter for default)
```

### 3. Enter Your Domains

```
Enter domain name: thoughtlesslabs.com
Server directory for thoughtlesslabs.com: thoughtlesslabs

Enter domain name: www.thoughtlesslabs.com
Server directory for www.thoughtlesslabs.com: thoughtlesslabs

Enter domain name: thoughtlessopinions.com
Server directory for thoughtlessopinions.com: thoughtlessopinions

Enter domain name: www.thoughtlessopinions.com
Server directory for www.thoughtlessopinions.com: thoughtlessopinions

Enter domain name: thoughtlessmarketing.com
Server directory for thoughtlessmarketing.com: public_html

Enter domain name: www.thoughtlessmarketing.com
Server directory for www.thoughtlessmarketing.com: public_html

Enter domain name: (press Enter to finish)
```

### 4. Enter Your Email

```
Email address for Let's Encrypt notifications: your-email@example.com
```

## Done

Your configuration will be saved to `~/.config/certbot-server/config.json`

## Test Your Setup

```bash
# Test SSH connection
ssh -i ~/.ssh/id_rsa -p 21098 thoupnrm@162.254.39.144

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
0 3 1 */2 * /Users/johndietrich/Documents/Coding/certbot-automation/certbot-server renew >> ~/.local/log/certbot-renewal.log 2>&1
```

Or use the included renewal script:

```
0 3 1 */2 * /Users/johndietrich/Documents/Coding/certbot-automation/certbot_renew.sh
```

## Share With Others

The tool is now completely shell-agnostic and shareable! Just:

1. Remove your personal `~/.config/certbot-server/config.json` file
2. Push to GitHub
3. Others can clone and run `./install.sh` then `certbot-server setup`

No more hardcoded credentials or shell-specific dependencies!
