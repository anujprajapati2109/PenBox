# PenBox - A Recon Toolkit

A comprehensive penetration testing and reconnaissance toolkit with GUI interface.

## Features

- **WHOIS Lookup** - Domain registration information
- **Subdomain Scanner** - Discover subdomains with accurate counting
- **HTTP Headers** - Analyze security headers
- **Port Scanner** - Network port enumeration
- **SSL Certificate Checker** - Certificate analysis
- **Directory Brute-Forcer** - Hidden directory discovery
- **XSS Scanner** - Cross-Site Scripting vulnerability detection

## Quick Start

### GUI Mode
```bash
run_gui.bat
```

### Command Line
```bash
python -m anujscan.cli
```

## Installation

1. Install Python 3.8+
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage Examples

### GUI Interface
- Launch with `run_gui.bat`
- Select scan type from dropdown
- Enter target domain/IP
- Click "Run Scan"

### Command Line
```bash
python -m anujscan.cli --target example.com --module subdomain
```

## Modules

## Security Notice

This tool is for authorized testing only. Users are responsible for compliance with applicable laws and regulations.

## License

MIT License - See LICENSE file for details.
