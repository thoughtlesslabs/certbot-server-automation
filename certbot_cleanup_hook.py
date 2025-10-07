#!/usr/bin/env python3
"""
Certbot Cleanup Hook Script
This script is called by certbot to clean up challenge files after validation
"""

import os
import sys
import subprocess
from pathlib import Path

# Import config manager
sys.path.insert(0, str(Path(__file__).parent))
from config_manager import get_config

# Load configuration
config = get_config()
if not config:
    print("❌ Configuration not found. Run: python3 config_manager.py", file=sys.stderr)
    sys.exit(1)

DOMAIN_DIRECTORY_MAP = config.get('domain_directory_map', {})
SSH_HOST = config.get('ssh_host')
SSH_PORT = config.get('ssh_port', 22)
SSH_USER = config.get('ssh_user')
SSH_KEY = os.path.expanduser(config.get('ssh_key', '~/.ssh/id_rsa'))

def run_ssh_command(command):
    """Run a command on the remote server via SSH"""
    # Build SSH command
    ssh_cmd = [
        'ssh',
        '-i', SSH_KEY,
        '-p', str(SSH_PORT),
        '-o', 'StrictHostKeyChecking=no',
        '-o', 'UserKnownHostsFile=/dev/null',
        '-o', 'LogLevel=ERROR',
        f'{SSH_USER}@{SSH_HOST}',
        command
    ]
    
    # Get the original user if running under sudo
    original_user = os.environ.get('SUDO_USER')
    
    if original_user:
        # Run SSH as the original user to access their SSH keys
        ssh_cmd = ['sudo', '-u', original_user] + ssh_cmd
    
    try:
        result = subprocess.run(ssh_cmd, capture_output=True, text=True, check=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def main():
    # Get environment variables set by certbot
    domain = os.environ.get('CERTBOT_DOMAIN')
    token = os.environ.get('CERTBOT_TOKEN')
    
    if not all([domain, token]):
        print("❌ Missing required environment variables from certbot", file=sys.stderr)
        sys.exit(1)
    
    if domain not in DOMAIN_DIRECTORY_MAP:
        print(f"❌ Unknown domain: {domain}", file=sys.stderr)
        sys.exit(1)
    
    directory = DOMAIN_DIRECTORY_MAP[domain]
    remote_path = f"./{directory}/.well-known/acme-challenge/{token}"
    
    print(f"🧹 [CLEANUP] Removing challenge for {domain}")
    print(f"Token: {token}")
    print(f"Directory: {directory}")
    
    # Remove challenge file
    success, output = run_ssh_command(f"rm -f {remote_path}")
    if success:
        print(f"✅ Challenge file cleaned up for {domain}")
    else:
        print(f"⚠️ Failed to cleanup challenge file for {domain}: {output}", file=sys.stderr)
        # Don't exit with error for cleanup failures

if __name__ == '__main__':
    main() 