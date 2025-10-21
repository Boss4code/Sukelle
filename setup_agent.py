#!/usr/bin/env python3

import subprocess
import sys
import platform
import json
import os

def run_command(command, capture_output=True):
    """Run a shell command and return its exit code, stdout, and stderr."""
    try:
        result = subprocess.run(command, shell=True, capture_output=capture_output, text=True, check=True)
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except subprocess.CalledProcessError as e:
        return e.returncode, e.stdout.strip(), e.stderr.strip()

def detect_os():
    """Detect the operating system and specific distribution."""
    os_name = platform.system().lower()
    if os_name == "linux":
        try:
            with open("/etc/os-release", "r") as f:
                content = f.read()
                distro = None
                for line in content.splitlines():
                    if line.startswith("ID="):
                        distro = line.split("=")[1].strip().strip('"')
                        break
                if distro in ["ubuntu", "debian", "pop", "elementary", "linuxmint"]:
                    return "debian"
                elif distro == "centos":
                    return "centos"
                elif distro == "fedora":
                    return "fedora"
                elif distro == "arch":
                    return "arch"
                else:
                    print(f"Unsupported Linux distribution: {distro}")
                    return "unknown"
        except FileNotFoundError:
            print("/etc/os-release not found. Treating as generic Linux.")
            return "unknown"
    elif os_name == "darwin":
        return "macos"
    elif os_name == "windows":
        return "windows"
    else:
        print(f"Unsupported OS: {os_name}")
        return "unknown"

def check_command(command):
    """Check if a command is available."""
    code, _, _ = run_command(f"which {command} >/dev/null 2>&1 || echo 'not found'", capture_output=False)
    return code == 0

def update_package_manager(os_type):
    """Update the package manager."""
    print(f"Updating package manager for {os_type}...")
    if os_type == "debian":
        run_command("sudo apt update && sudo apt upgrade -y")
    elif os_type == "centos":
        run_command("sudo yum update -y")
    elif os_type == "fedora":
        run_command("sudo dnf update -y")
    elif os_type == "arch":
        run_command("sudo pacman -Syu --noconfirm")
    elif os_type == "macos":
        if check_command("brew"):
            run_command("brew update && brew upgrade")
        else:
            print("Homebrew not found. Installing Homebrew...")
            run_command('/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"')
            run_command("brew update")
    elif os_type == "windows":
        if check_command("choco"):
            run_command("choco upgrade all -y")
        elif check_command("scoop"):
            run_command("scoop update *")
        else:
            print("Neither Chocolatey nor Scoop found. Please install a package manager manually.")
    else:
        print(f"No update method for {os_type}")

def install_packages(os_type, packages):
    """Install system packages."""
    if not packages:
        return
    print(f"Installing system packages for {os_type}: {packages}")
    if os_type == "debian":
        run_command(f"sudo apt install -y {' '.join(packages)}")
    elif os_type == "centos":
        run_command(f"sudo yum install -y {' '.join(packages)}")
    elif os_type == "fedora":
        run_command(f"sudo dnf install -y {' '.join(packages)}")
    elif os_type == "arch":
        run_command(f"sudo pacman -S --noconfirm {' '.join(packages)}")
    elif os_type == "macos":
        run_command(f"brew install {' '.join(packages)}")
    elif os_type == "windows":
        if check_command("choco"):
            run_command(f"choco install -y {' '.join(packages)}")
        elif check_command("scoop"):
            run_command(f"scoop install {' '.join(packages)}")
        else:
            print("No package manager found for Windows.")
    else:
        print(f"No installation method for {os_type}")

def install_snap_apps(apps):
    """Install apps using snap."""
    if not apps or not check_command("snap"):
        if apps:
            print("Snap is not installed. Skipping snap apps.")
        return
    print(f"Installing snap apps: {apps}")
    for app in apps:
        run_command(f"sudo snap install {app}")

def install_python_packages(packages):
    """Install Python packages."""
    if not packages:
        return
    print(f"Installing Python packages: {packages}")
    run_command(f"pip3 install {' '.join(packages)} --user")

def install_other(others):
    """Install other software (e.g., via custom commands)."""
    for item in others:
        app, command = item
        print(f"Installing {app} with custom command: {command}")
        run_command(command)

def load_config(config_file="setup_config.json"):
    """Load configuration from JSON file."""
    if not os.path.exists(config_file):
        print(f"Configuration file {config_file} not found. Using default config.")
        return get_default_config()
    with open(config_file, "r") as f:
        return json.load(f)

def get_default_config():
    """Get default configuration."""
    return {
        "system_packages": [
            "curl", "wget", "git", "vim", "htop", "build-essential"
        ],
        "snap_apps": [
            "vscode", "spotify"
        ],
        "python_packages": [
            "requests", "flask", "numpy"
        ],
        "other": [
            # ["app_name", "installation_command"]
        ]
    }

def setup_agent(config_file=None):
    """Main setup function."""
    config = load_config(config_file) if config_file else get_default_config()
    
    os_type = detect_os()
    if os_type == "unknown":
        print("OS detection failed. Exiting.")
        return
    
    print(f"Detected OS: {os_type}")
    update_package_manager(os_type)
    
    install_packages(os_type, config.get("system_packages", []))
    install_snap_apps(config.get("snap_apps", []))
    install_python_packages(config.get("python_packages", []))
    install_other(config.get("other", []))
    
    print("Setup completed successfully!")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Setup agent for installing software on various OS.")
    parser.add_argument("--config", type=str, help="Path to configuration JSON file")
    args = parser.parse_args()
    
    setup_agent(args.config)
