#!/usr/bin/env python3
"""
Configuration Manager for Certbot Server Automation
Handles storage and retrieval of user-specific configuration
"""

import json
import os
import sys
from pathlib import Path

# Try to import TUI components, fall back to basic mode if not available
try:
    from tui_components import (
        console, print_banner, print_header, print_success, print_error,
        print_warning, interactive_ssh_setup, interactive_domain_setup,
        interactive_email_setup, show_setup_summary, create_config_table,
        create_domain_table
    )
    TUI_AVAILABLE = True
except ImportError:
    TUI_AVAILABLE = False

CONFIG_DIR = Path.home() / '.config' / 'certbot-server'
CONFIG_FILE = CONFIG_DIR / 'config.json'

def ensure_config_dir():
    """Ensure configuration directory exists"""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

def get_config():
    """Load configuration from file"""
    if not CONFIG_FILE.exists():
        return None
    
    try:
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading config: {e}")
        return None

def save_config(config):
    """Save configuration to file"""
    ensure_config_dir()
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        os.chmod(CONFIG_FILE, 0o600)  # Secure permissions
        return True
    except Exception as e:
        print(f"Error saving config: {e}")
        return False

def setup_config():
    """Interactive setup for first-time configuration"""
    if TUI_AVAILABLE:
        return setup_config_tui()
    else:
        return setup_config_basic()


def setup_config_tui():
    """Interactive setup with beautiful TUI"""
    print_banner()
    
    # SSH Setup
    ssh_config = interactive_ssh_setup()
    if not ssh_config:
        print_error("Setup cancelled")
        return None
    
    # Domain Setup
    domains, domain_map = interactive_domain_setup()
    if not domains:
        print_error("Setup cancelled")
        return None
    
    # Email Setup
    email = interactive_email_setup()
    if not email:
        print_error("Setup cancelled")
        return None
    
    # Build complete config
    config = {**ssh_config}
    config['domains'] = domains
    config['domain_directory_map'] = domain_map
    config['email'] = email
    
    # Show summary and confirm
    if not show_setup_summary(config):
        print_warning("Configuration not saved")
        return None
    
    # Save configuration
    if save_config(config):
        console.print()
        print_success("Configuration saved successfully!")
        console.print(f"[dim]Config file: {CONFIG_FILE}[/dim]")
        console.print()
    else:
        print_error("Failed to save configuration")
        return None
    
    return config


def setup_config_basic():
    """Basic setup without TUI (fallback)"""
    print("🔧 Certbot Server Automation Configuration Setup")
    print("=================================================")
    print("")
    print("This wizard will help you configure the automation.")
    print("")
    
    config = {}
    
    # SSH Connection Details
    print("SSH Connection Settings")
    print("-----------------------")
    ssh_host = input("SSH hostname or IP address: ").strip()
    ssh_port = input("SSH port (default 22): ").strip() or "22"
    ssh_user = input("SSH username: ").strip()
    
    # Optional SSH key path
    print("")
    print("SSH key file (press Enter to use default ~/.ssh/id_rsa):")
    ssh_key = input("SSH key path: ").strip() or "~/.ssh/id_rsa"
    
    config['ssh_host'] = ssh_host
    config['ssh_port'] = int(ssh_port)
    config['ssh_user'] = ssh_user
    config['ssh_key'] = ssh_key
    
    print("")
    print("Now, let's set up your domain mappings.")
    print("Enter your domains and their corresponding server directories.")
    print("")
    
    domains = []
    domain_map = {}
    
    while True:
        domain = input("Enter domain name (or press Enter to finish): ").strip()
        if not domain:
            if len(domains) == 0:
                print("You must enter at least one domain!")
                continue
            break
        
        directory = input(f"Server directory for {domain}: ").strip()
        
        domains.append(domain)
        domain_map[domain] = directory
        print(f"✅ Added: {domain} → {directory}")
        print("")
    
    config['domains'] = domains
    config['domain_directory_map'] = domain_map
    
    # Email for Let's Encrypt
    print("")
    email = input("Email address for Let's Encrypt notifications: ").strip()
    config['email'] = email
    
    # Save configuration
    if save_config(config):
        print("")
        print("✅ Configuration saved successfully!")
        print(f"Config file: {CONFIG_FILE}")
        print("")
        print("You can edit this file directly or run this setup again to reconfigure.")
    else:
        print("❌ Failed to save configuration")
        return None
    
    return config

def get_or_create_config():
    """Get existing config or run setup if not exists"""
    config = get_config()
    if config is None:
        print("No configuration found. Running first-time setup...")
        print("")
        config = setup_config()
    return config

def display_config():
    """Display current configuration"""
    config = get_config()
    if not config:
        if TUI_AVAILABLE:
            print_error("No configuration found. Run setup first.")
        else:
            print("No configuration found. Run setup first.")
        return
    
    if TUI_AVAILABLE:
        console.print()
        print_header("Configuration")
        console.print(create_config_table(config))
        console.print()
        console.print(create_domain_table(config.get('domain_directory_map', {})))
        console.print()
    else:
        print("📋 Current Configuration")
        print("========================")
        print(f"SSH Host: {config.get('ssh_host', 'N/A')}")
        print(f"SSH Port: {config.get('ssh_port', 'N/A')}")
        print(f"SSH User: {config.get('ssh_user', 'N/A')}")
        print(f"SSH Key: {config.get('ssh_key', 'N/A')}")
        print(f"Email: {config.get('email', 'N/A')}")
        print("")
        print("Domain Mappings:")
        for domain, directory in config.get('domain_directory_map', {}).items():
            print(f"  {domain} → {directory}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'show':
        display_config()
    elif len(sys.argv) > 1 and sys.argv[1] == 'reset':
        if CONFIG_FILE.exists():
            CONFIG_FILE.unlink()
            print("✅ Configuration reset. Run setup to create new config.")
        else:
            print("No configuration to reset.")
    else:
        setup_config()

