# Setup Agent

This is a cross-platform setup agent written in Python that can install and configure various software packages on your laptop or computer.

## Features

- **OS Detection**: Automatically detects the operating system (Linux distributions, macOS, Windows).
- **Package Management**: Supports apt, yum, dnf, pacman, Homebrew, Chocolatey, and Scoop.
- **Software Installation**:
  - System packages (curl, git, vim, etc.)
  - Snap applications (VS Code, Spotify, etc.)
  - Python packages (requests, Flask, NumPy, etc.)
  - Custom installations (Google Chrome, Docker, Node.js, etc.)
- **Configurable**: Uses a JSON configuration file to specify what to install.
- **Non-Interactive**: Designed to run without user input for automated setups.

## Requirements

- Python 3.6+
- Administrative privileges (sudo on Linux/macOS, Administrator on Windows)

## Usage

1. Edit `setup_config.json` to customize the packages and software to install.
2. Run the setup agent:

```
python3 setup_agent.py
```

You can also specify a different configuration file:

```
python3 setup_agent.py --config my_config.json
```

## Configuration

The `setup_config.json` file allows you to specify:

- `system_packages`: List of system packages to install
- `snap_apps`: List of applications to install via Snap (Linux only)
- `python_packages`: List of Python packages to install via pip
- `other`: List of custom installations, each with a name and command

Example:

```json
{
    "system_packages": ["curl", "git"],
    "snap_apps": ["vscode", "spotify"],
    "python_packages": ["requests"],
    "other": [
        ["Google Chrome", "installation command here"]
    ]
}
```

## Supported OS

- Debian/Ubuntu-based Linux distributions
- CentOS/RHEL
- Fedora
- Arch Linux
- macOS (requires Homebrew)
- Windows (requires Chocolatey or Scoop)

## Notes

- On Debian-based systems, ensure `snapd` is installed for Snap apps.
- Some installations may require internet access and may take time.
- Always review the configuration before running to avoid unwanted installations.

## Disclaimer

This script performs system modifications. Use at your own risk and ensure you have backups. The author is not responsible for any damage caused by using this script.
