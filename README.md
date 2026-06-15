# Network Diagnostics Toolkit

A Python-based network troubleshooting utility designed for IT Support, Help Desk, and System Administration environments.

The tool automates common network diagnostic tasks, helping identify connectivity, DNS, and system-related issues quickly and consistently.

## Features

### Connectivity Testing

* Ping test to Google DNS (8.8.8.8)
* Ping test to Cloudflare DNS (1.1.1.1)
* Ping test to custom hosts
* Internet connectivity verification

### DNS Diagnostics

* DNS resolution checks
* Hostname lookup
* Domain validation

### System Information

* Operating system detection
* Hostname identification
* Basic environment information

### Cross-Platform Support

Compatible with:

* Windows
* Linux

## Technologies Used

* Python 3
* subprocess
* socket
* platform
* os

## Use Cases

This tool can assist with:

* Internet connectivity troubleshooting
* DNS resolution problems
* Basic network health checks
* Help Desk diagnostics
* IT Support investigations
* System verification tasks

## Project Structure

```text id="vvq07q"
network-diagnostics-tool/
├── diagnostics.py
├── README.md
└── requirements.txt
```

## Requirements

* Python 3.10 or newer

Verify installation:

```bash id="n8g7p3"
python --version
```

## Installation

Clone the repository:

```bash id="vttrq3"
git clone https://github.com/yourusername/network-diagnostics-tool.git
```

Navigate to the project folder:

```bash id="mwz5qg"
cd network-diagnostics-tool
```

## Usage

Run the script:

```bash id="qif3ih"
python diagnostics.py
```

## Example Output

```text id="vwy22h"

 Network Diagnostics Report


Hostname: DESKTOP-ABC123
Operating System: Windows 11

Connectivity Tests

8.8.8.8       Reachable
1.1.1.1       Reachable
google.com    Reachable

DNS Resolution

google.com -> 142.250.xxx.xxx

Status: Network operating normally
```

## Learning Objectives

This project was developed to practice:

* Network diagnostics automation
* Python scripting
* System administration concepts
* Cross-platform development
* Troubleshooting workflows
* IT Support automation

## Future Improvements

Planned enhancements:

* Traceroute functionality
* Port scanning
* JSON report export
* Log generation
* Email reporting
* Graphical user interface (GUI)
* Multi-host monitoring

## License

MIT License
