#!/usr/bin/env python3
"""
Certbot Authentication Hook Script
This script is called by certbot for each domain challenge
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
    validation = os.environ.get('CERTBOT_VALIDATION')
    
    if not all([domain, token, validation]):
        print("❌ Missing required environment variables from certbot", file=sys.stderr)
        sys.exit(1)
    
    if domain not in DOMAIN_DIRECTORY_MAP:
        print(f"❌ Unknown domain: {domain}", file=sys.stderr)
        sys.exit(1)
    
    directory = DOMAIN_DIRECTORY_MAP[domain]
    remote_path = f"./{directory}/.well-known/acme-challenge/{token}"
    
    print(f"📤 [AUTH] Uploading challenge for {domain}")
    print(f"Token: {token}")
    print(f"Directory: {directory}")
    
    # Create directory structure
    success, output = run_ssh_command(f'mkdir -p ./{directory}/.well-known/acme-challenge/')
    if not success:
        print(f"❌ Failed to create directory: {output}", file=sys.stderr)
        sys.exit(1)
    
    # Upload challenge file
    success, output = run_ssh_command(f"echo '{validation}' > {remote_path}")
    if not success:
        print(f"❌ Failed to upload challenge file: {output}", file=sys.stderr)
        sys.exit(1)
    
    # Verify upload
    success, output = run_ssh_command(f"cat {remote_path}")
    if success and validation.strip() in output:
        print(f"✅ Challenge file uploaded and verified for {domain}")
    else:
        print(f"⚠️ Challenge file verification failed for {domain}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main() 