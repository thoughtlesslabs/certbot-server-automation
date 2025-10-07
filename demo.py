#!/usr/bin/env python3
"""
Demo/Test Mode for Certbot Server Automation
Shows the full workflow without requiring real credentials
"""

import sys
import time
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.absolute()))

try:
    from tui_components import (
        console, print_banner, print_success, print_error,
        print_warning, print_info, create_config_table,
        create_domain_table
    )
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    TUI_AVAILABLE = True
except ImportError:
    TUI_AVAILABLE = False
    print("⚠️  TUI dependencies not installed. Run: pip3 install -r requirements.txt")
    sys.exit(1)


def demo_setup():
    """Simulate the setup process"""
    print_banner()
    console.print()
    
    print_info("Welcome! Let's set up your SSL certificate automation.")
    console.print()
    
    # Simulate SSH setup
    print_info("Step 1: SSH Connection Setup")
    console.print()
    
    demo_config = {
        'ssh_host': 'demo-server.example.com',
        'ssh_port': 22,
        'ssh_user': 'demouser',
        'ssh_key': '~/.ssh/id_rsa'
    }
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("[bright_green]Collecting SSH info...", total=100)
        for i in range(100):
            time.sleep(0.01)
            progress.advance(task)
    
    console.print(f"  [bright_green]✓[/bright_green] Host: [white]{demo_config['ssh_host']}[/white]")
    console.print(f"  [bright_green]✓[/bright_green] Port: [white]{demo_config['ssh_port']}[/white]")
    console.print(f"  [bright_green]✓[/bright_green] User: [white]{demo_config['ssh_user']}[/white]")
    console.print(f"  [bright_green]✓[/bright_green] Key:  [white]{demo_config['ssh_key']}[/white]")
    console.print()
    
    # Simulate domain setup
    print_info("Step 2: Domain Configuration")
    console.print()
    
    domains = ['example.com', 'www.example.com', 'blog.example.com']
    domain_map = {
        'example.com': 'public_html',
        'www.example.com': 'public_html',
        'blog.example.com': 'blog'
    }
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("[bright_green]Adding domains...", total=len(domains))
        for domain in domains:
            time.sleep(0.3)
            console.print(f"  [bright_green]✓[/bright_green] Added: [white]{domain}[/white] → [bright_green]{domain_map[domain]}[/bright_green]")
            progress.advance(task)
    
    console.print()
    
    # Email
    email = 'admin@example.com'
    console.print(f"[bright_green]✓[/bright_green] Email: [white]{email}[/white]")
    console.print()
    
    # Full config
    config = {**demo_config, 'domains': domains, 'domain_directory_map': domain_map, 'email': email}
    
    # Show summary
    console.print()
    console.print("═" * 80, style="green")
    console.print()
    
    ssh_info = f"""[bright_green bold]Server:[/bright_green bold] [white]{config['ssh_user']}@{config['ssh_host']}:{config['ssh_port']}[/white]
[bright_green bold]SSH Key:[/bright_green bold] [white]{config['ssh_key']}[/white]"""
    
    console.print(Panel(ssh_info, title="[bold green]SSH Connection[/bold green]", border_style="green"))
    console.print()
    
    console.print(create_domain_table(domain_map))
    console.print()
    
    console.print(Panel(
        f"[bright_green bold]Email:[/bright_green bold] [white]{email}[/white]", 
        border_style="green"
    ))
    console.print()
    
    print_success("Configuration saved!")
    console.print()
    
    return config


def demo_certificate_generation(config):
    """Simulate certificate generation"""
    console.print()
    console.print("═" * 80, style="green")
    console.print()
    
    print_info("Starting certificate generation...")
    console.print()
    
    # Show config
    config_text = f"""[bright_green bold]Server:[/bright_green bold] [white]{config['ssh_user']}@{config['ssh_host']}[/white]
[bright_green bold]Email:[/bright_green bold] [white]{config['email']}[/white]
[bright_green bold]Domains:[/bright_green bold] [white]{', '.join(config['domains'])}[/white]"""
    
    console.print(Panel(config_text, title="[bold green]Configuration[/bold green]", border_style="green"))
    console.print()
    
    # Simulate cleanup
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("[bright_green]Cleaning up old challenge files...", total=100)
        for i in range(100):
            time.sleep(0.01)
            progress.advance(task)
    
    print_success("Challenge files cleaned")
    console.print()
    
    # Simulate certbot for each domain
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style="green", finished_style="bright_green"),
        console=console
    ) as progress:
        task = progress.add_task("[bright_green]Processing domains...", total=len(config['domains']))
        
        for domain in config['domains']:
            progress.update(task, description=f"[bright_green]Processing {domain}...")
            time.sleep(0.8)
            
            # Show auth hook
            console.print(f"  [bright_green]✓[/bright_green] Uploaded challenge for [white]{domain}[/white]")
            time.sleep(0.3)
            console.print(f"  [bright_green]✓[/bright_green] Verified challenge for [white]{domain}[/white]")
            time.sleep(0.3)
            
            progress.advance(task)
    
    console.print()
    time.sleep(0.5)
    
    print_success("All certificates generated successfully!")
    console.print("[dim]Certificates saved in /etc/letsencrypt/live/[/dim]")
    console.print()


def main():
    """Run the demo"""
    console.print()
    console.print("[bold bright_green]╔═══════════════════════════════════════════════════════════╗[/bold bright_green]")
    console.print("[bold bright_green]║[/bold bright_green]                    [bold white]DEMO MODE[/bold white]                            [bold bright_green]║[/bold bright_green]")
    console.print("[bold bright_green]║[/bold bright_green]     [dim]Simulating the full workflow with test data[/dim]      [bold bright_green]║[/bold bright_green]")
    console.print("[bold bright_green]╔═══════════════════════════════════════════════════════════╗[/bold bright_green]")
    console.print()
    
    time.sleep(1)
    
    # Setup
    config = demo_setup()
    
    time.sleep(1)
    
    # Generate certificates
    demo_certificate_generation(config)
    
    console.print()
    console.print("═" * 80, style="green")
    console.print()
    console.print("[bold bright_green]Demo Complete![/bold bright_green]")
    console.print()
    console.print("[dim]This was a simulation. To use the real tool, run:[/dim]")
    console.print()
    console.print("  [bright_green]certbot-server[/bright_green]")
    console.print()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        console.print()
        console.print("[yellow]Demo cancelled[/yellow]")
        console.print()

