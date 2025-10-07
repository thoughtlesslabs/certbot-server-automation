#!/bin/bash
# Certbot Automated Renewal Script
# This script runs non-interactively for cron jobs

# Set up paths
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
CONFIG_FILE="$HOME/.config/certbot-namecheap/config.json"
LOG_DIR="$HOME/.local/log/certbot-namecheap"
LOG_FILE="$LOG_DIR/renewal-$(date +%Y%m%d-%H%M%S).log"

# Create log directory
mkdir -p "$LOG_DIR"

# Logging function
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "========================================="
log "Starting Certbot Renewal Process"
log "========================================="

# Check if config exists
if [ ! -f "$CONFIG_FILE" ]; then
    log "ERROR: Configuration file not found: $CONFIG_FILE"
    log "Run: python3 $SCRIPT_DIR/config_manager.py"
    exit 1
fi

# Load configuration
log "Loading configuration from $CONFIG_FILE"

# Extract domains and email from config
DOMAINS=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    config = json.load(f)
    domains = config.get('domains', [])
    print(' '.join(['-d ' + d for d in domains]))
")

EMAIL=$(python3 -c "
import json
with open('$CONFIG_FILE') as f:
    config = json.load(f)
    print(config.get('email', ''))
")

if [ -z "$DOMAINS" ]; then
    log "ERROR: No domains configured"
    exit 1
fi

log "Domains: $DOMAINS"
log "Email: $EMAIL"

# Check if hook scripts exist
if [ ! -f "$SCRIPT_DIR/certbot_auth_hook.py" ] || [ ! -f "$SCRIPT_DIR/certbot_cleanup_hook.py" ]; then
    log "ERROR: Hook scripts not found in $SCRIPT_DIR"
    exit 1
fi

log "Hook scripts found"

# Run certbot renewal
log "Running certbot renewal..."
sudo certbot certonly \
    --manual \
    --preferred-challenges=http \
    --manual-auth-hook "python3 $SCRIPT_DIR/certbot_auth_hook.py" \
    --manual-cleanup-hook "python3 $SCRIPT_DIR/certbot_cleanup_hook.py" \
    --email "$EMAIL" \
    --agree-tos \
    --non-interactive \
    --keep-until-expiring \
    $DOMAINS >> "$LOG_FILE" 2>&1

RESULT=$?

if [ $RESULT -eq 0 ]; then
    log "SUCCESS: Certificate renewal completed successfully"
    log "Certificates are saved in /etc/letsencrypt/live/"
    
    # Clean up old logs (keep last 30 days)
    find "$LOG_DIR" -name "renewal-*.log" -mtime +30 -delete
else
    log "ERROR: Certificate renewal failed with exit code $RESULT"
    log "Check the log file for details: $LOG_FILE"
fi

log "========================================="
log "Renewal process finished"
log "========================================="

exit $RESULT

