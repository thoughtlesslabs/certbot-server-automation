#!/usr/bin/env python3
"""
Setup configuration for certbot-server-automation
Allows installation via pip/pipx
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="certbot-server-automation",
    version="1.0.0",
    description="Automate Let's Encrypt SSL certificates for remote shared hosting servers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/certbot-server-automation",
    license="MIT",
    py_modules=[
        "config_manager",
        "tui_components",
        "certbot_auth_hook",
        "certbot_cleanup_hook",
    ],
    scripts=[
        "certbot-server",
        "demo.py",
        "certbot_renew.sh",
    ],
    python_requires=">=3.6",
    install_requires=[
        # No required dependencies - optional TUI dependencies below
    ],
    extras_require={
        "tui": [
            "rich>=13.7.0",
            "questionary>=2.0.1",
            "prompt-toolkit>=3.0.43",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS :: MacOS X",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Security",
        "Topic :: System :: Systems Administration",
    ],
    keywords="ssl tls letsencrypt certbot automation shared-hosting",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/certbot-server-automation/issues",
        "Source": "https://github.com/yourusername/certbot-server-automation",
    },
)

