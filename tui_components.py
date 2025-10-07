#!/usr/bin/env python3
"""
Terminal UI Components for Certbot Server Automation
Beautiful, interactive terminal interface using Rich and Questionary
"""

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.table import Table
from rich.tree import Tree
from rich.text import Text
from rich import box
from rich.layout import Layout
from rich.live import Live
from rich.prompt import Prompt, Confirm
import questionary
from questionary import Style

# Initialize Rich console
console = Console()

# Custom style for questionary prompts - using vibrant green theme
custom_style = Style([
    ('qmark', 'fg:#00ff41 bold'),       # Question mark - bright green
    ('question', 'bold'),                # Question text
    ('answer', 'fg:#00ff41 bold'),      # User's answer - bright green
    ('pointer', 'fg:#00ff41 bold'),     # Pointer in select - bright green
    ('highlighted', 'fg:#00ff41 bold'), # Highlighted choice - bright green
    ('selected', 'fg:#00ff41'),         # Selected items - bright green
    ('separator', 'fg:#00ff41'),        # Separator - bright green
    ('instruction', 'fg:#666666'),       # Instructions - subtle gray
    ('text', ''),                        # Plain text
    ('disabled', 'fg:#666666 italic')   # Disabled items - gray
])


def print_banner():
    """Display application banner"""
    banner = r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     ██████╗███████╗██████╗ ████████╗██████╗  ██████╗ ████████╗║
    ║    ██╔════╝██╔════╝██╔══██╗╚══██╔══╝██╔══██╗██╔═══██╗╚══██╔══╝║
    ║    ██║     █████╗  ██████╔╝   ██║   ██████╔╝██║   ██║   ██║   ║
    ║    ██║     ██╔══╝  ██╔══██╗   ██║   ██╔══██╗██║   ██║   ██║   ║
    ║    ╚██████╗███████╗██║  ██║   ██║   ██████╔╝╚██████╔╝   ██║   ║
    ║     ╚═════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═════╝  ╚═════╝    ╚═╝   ║
    ║                                                              ║
    ║              🔐  SSL Certificate Automation                  ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold green")


def print_header(title, subtitle=None):
    """Print a styled header"""
    if subtitle:
        header = f"[bold green]{title}[/bold green]\n[dim white]{subtitle}[/dim white]"
    else:
        header = f"[bold green]{title}[/bold green]"
    
    console.print(Panel(header, box=box.DOUBLE, border_style="green"))
    console.print()


def print_success(message):
    """Print a success message"""
    console.print(f"✅ [bold green]{message}[/bold green]")


def print_error(message):
    """Print an error message"""
    console.print(f"❌ [bold red]{message}[/bold red]")


def print_warning(message):
    """Print a warning message"""
    console.print(f"⚠️  [bold yellow]{message}[/bold yellow]")


def print_info(message):
    """Print an info message"""
    console.print(f"ℹ️  [bold bright_green]{message}[/bold bright_green]")


def create_config_table(config):
    """Create a beautiful table displaying configuration"""
    table = Table(title="Current Configuration", box=box.ROUNDED, border_style="green")
    
    table.add_column("Setting", style="bright_green bold", no_wrap=True)
    table.add_column("Value", style="white")
    
    table.add_row("SSH Host", config.get('ssh_host', 'N/A'))
    table.add_row("SSH Port", str(config.get('ssh_port', 'N/A')))
    table.add_row("SSH User", config.get('ssh_user', 'N/A'))
    table.add_row("SSH Key", config.get('ssh_key', 'N/A'))
    table.add_row("Email", config.get('email', 'N/A'))
    table.add_row("Domains", str(len(config.get('domains', []))))
    
    return table


def create_domain_table(domain_map):
    """Create a table showing domain mappings"""
    table = Table(title="Domain Mappings", box=box.ROUNDED, border_style="green")
    
    table.add_column("Domain", style="bright_green bold", no_wrap=True)
    table.add_column("Server Directory", style="white")
    
    for domain, directory in domain_map.items():
        table.add_row(domain, directory)
    
    return table


def interactive_ssh_setup():
    """Interactive SSH connection setup using questionary"""
    console.print()
    print_header("SSH Connection Setup", "Configure your remote server connection")
    
    questions = [
        {
            'type': 'text',
            'name': 'ssh_host',
            'message': 'SSH hostname or IP address:',
            'validate': lambda text: len(text) > 0 or "Please enter a hostname"
        },
        {
            'type': 'text',
            'name': 'ssh_port',
            'message': 'SSH port:',
            'default': '22',
            'validate': lambda text: text.isdigit() and 1 <= int(text) <= 65535 or "Please enter a valid port number"
        },
        {
            'type': 'text',
            'name': 'ssh_user',
            'message': 'SSH username:',
            'validate': lambda text: len(text) > 0 or "Please enter a username"
        },
        {
            'type': 'text',
            'name': 'ssh_key',
            'message': 'SSH key file path:',
            'default': '~/.ssh/id_rsa'
        }
    ]
    
    answers = questionary.prompt(questions, style=custom_style)
    
    if answers:
        return {
            'ssh_host': answers['ssh_host'],
            'ssh_port': int(answers['ssh_port']),
            'ssh_user': answers['ssh_user'],
            'ssh_key': answers['ssh_key']
        }
    return None


def interactive_domain_setup():
    """Interactive domain setup"""
    console.print()
    print_header("Domain Configuration", "Map your domains to server directories")
    
    domains = []
    domain_map = {}
    
    console.print("[dim]Enter your domains one by one. Press Ctrl+C when done.[/dim]\n")
    
    domain_num = 1
    while True:
        try:
            domain = questionary.text(
                f"Domain #{domain_num} (or press Enter to finish):",
                style=custom_style
            ).ask()
            
            if not domain:
                if len(domains) == 0:
                    print_warning("You must enter at least one domain!")
                    continue
                break
            
            directory = questionary.text(
                f"Server directory for {domain}:",
                default="public_html",
                style=custom_style
            ).ask()
            
            if directory:
                domains.append(domain)
                domain_map[domain] = directory
                print_success(f"Added: {domain} → {directory}")
                console.print()
                domain_num += 1
            
        except (KeyboardInterrupt, EOFError):
            if len(domains) == 0:
                print_error("Setup cancelled. You must configure at least one domain.")
                return None, None
            break
    
    return domains, domain_map


def interactive_email_setup():
    """Interactive email setup"""
    console.print()
    
    email = questionary.text(
        "Email for Let's Encrypt notifications:",
        validate=lambda text: '@' in text or "Please enter a valid email address",
        style=custom_style
    ).ask()
    
    return email


def show_setup_summary(config):
    """Display a beautiful summary of the setup"""
    console.print()
    print_header("Configuration Summary", "Review your settings")
    
    # SSH Configuration
    ssh_table = Table(box=box.ROUNDED, border_style="green", show_header=False)
    ssh_table.add_column("Key", style="bright_green bold")
    ssh_table.add_column("Value", style="white")
    ssh_table.add_row("SSH Host", config['ssh_host'])
    ssh_table.add_row("SSH Port", str(config['ssh_port']))
    ssh_table.add_row("SSH User", config['ssh_user'])
    ssh_table.add_row("SSH Key", config['ssh_key'])
    
    console.print(Panel(ssh_table, title="[bold green]SSH Connection[/bold green]", border_style="green"))
    
    # Domain mappings
    domain_table = create_domain_table(config['domain_directory_map'])
    console.print(domain_table)
    
    # Email
    console.print(Panel(
        f"[bright_green bold]Email:[/bright_green bold] [white]{config['email']}[/white]", 
        border_style="green"
    ))
    console.print()
    
    # Confirm
    return questionary.confirm(
        "Save this configuration?",
        default=True,
        style=custom_style
    ).ask()


def show_certbot_progress(domains):
    """Show progress during certbot execution"""
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style="green", finished_style="bright_green"),
        TaskProgressColumn(),
        console=console
    ) as progress:
        
        task = progress.add_task("[bright_green]Processing certificates...", total=len(domains))
        
        for domain in domains:
            progress.update(task, description=f"[bright_green]Processing {domain}...")
            yield domain
            progress.advance(task)


def create_status_panel(status, message):
    """Create a status panel"""
    status_colors = {
        'success': 'green',
        'error': 'red',
        'warning': 'yellow',
        'info': 'blue',
        'processing': 'cyan'
    }
    
    color = status_colors.get(status, 'white')
    
    return Panel(
        f"[{color}]{message}[/{color}]",
        border_style=color,
        box=box.ROUNDED
    )


def show_operation_menu():
    """Show main operation menu"""
    console.print()
    
    choices = [
        {'name': '▶  Generate/Renew Certificates', 'value': 'run'},
        {'name': '⚙  View Configuration', 'value': 'config'},
        {'name': '⚡ Setup/Reconfigure', 'value': 'setup'},
        {'name': '✓  Clean Challenge Files', 'value': 'clean'},
        {'name': '▤  Show Challenge Files', 'value': 'show'},
        {'name': '✕  Exit', 'value': 'exit'}
    ]
    
    choice = questionary.select(
        "What would you like to do?",
        choices=choices,
        style=custom_style
    ).ask()
    
    return choice


def show_challenge_files(directories, run_ssh_command):
    """Display challenge files in a tree structure"""
    console.print()
    print_header("Challenge Files on Server")
    
    tree = Tree("📁 Server Directories", guide_style="green")
    
    for directory in directories:
        dir_branch = tree.add(f"[bright_green]{directory}[/bright_green]")
        
        success, output = run_ssh_command(
            f"find ./{directory}/.well-known/acme-challenge/ -type f 2>/dev/null || echo ''"
        )
        
        if success and output.strip():
            files = output.strip().split('\n')
            for file in files:
                if file:
                    filename = file.split('/')[-1]
                    dir_branch.add(f"[white]📄 {filename}[/white]")
        else:
            dir_branch.add("[dim]No challenge files found[/dim]")
    
    console.print(tree)
    console.print()


def confirm_action(message, default=True):
    """Ask for confirmation"""
    return questionary.confirm(
        message,
        default=default,
        style=custom_style
    ).ask()


if __name__ == '__main__':
    # Demo the TUI components
    print_banner()
    print_header("Demo Mode", "Showcasing TUI components")
    
    print_success("This is a success message")
    print_error("This is an error message")
    print_warning("This is a warning message")
    print_info("This is an info message")
    
    console.print()
    console.print("Interactive components require running the full application.")

