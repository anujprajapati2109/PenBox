# PenBox - A Recon Toolkit

![PenBox](https://img.shields.io/badge/PenBox-Recon%20Toolkit-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A comprehensive penetration testing and reconnaissance toolkit with multi-tab GUI interface for concurrent scanning operations.

## 🚀 Features

### Core Modules
- **WHOIS Lookup** - Domain registration information
- **Subdomain Scanner** - Discover subdomains with accurate counting (2400+ wordlist)
- **HTTP Headers** - Analyze security headers
- **Port Scanner** - Network port enumeration
- **SSL Certificate Checker** - Certificate analysis
- **Directory Brute-Forcer** - Hidden directory discovery
- **XSS Scanner** - Cross-Site Scripting vulnerability detection

### Multi-Tab Interface
- **Concurrent Scanning** - Run multiple scans simultaneously
- **Browser-like Tabs** - Add/close tabs as needed
- **Independent Operations** - Each tab operates separately
- **Real-time Progress** - Live status updates per tab

## 📸 Screenshots

### Multi-Tab Interface
```
┌─────────────────────────────────────────────────┐
│ 🚀 PenBox - A Recon Toolkit                    │
├─────────────────────────────────────────────────┤
│ ➕ New Tab                                      │
├─────────────────────────────────────────────────┤
│ [Scan 1] [Scan 2] [Scan 3] [+]                │
│                                                 │
│ Target: [google.com        ] Scan: [Subdomain] │
│ [🔍 Run] [⏹ Stop] [🗑 Clear] [💾 Save]        │
│                                                 │
│ Status: Scanning... [████████████████████████]  │
│                                                 │
│ [Console] [Results]                             │
│ ┌─────────────────────────────────────────────┐ │
│ │ 🚀 Starting Subdomain Scanner scan...      │ │
│ │ ✅ Found: 166 active subdomains            │ │
│ └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- PyQt6

### Quick Setup
```bash
# Clone repository
git clone https://github.com/yourusername/penbox.git
cd penbox

# Install dependencies
pip install -r requirements.txt

# Launch GUI
python run.bat
# or
python penbox_multitab.py
```

## 🎯 Usage

### GUI Mode (Recommended)
```bash
# Multi-tab interface
python penbox_multitab.py

# Single-tab interface
python penbox.py
```

### Command Line
```bash
python -m anujscan.cli --target example.com --module subdomain
```

### Available Modules
- `whois` - WHOIS lookup
- `subdomain` - Subdomain enumeration
- `headers` - HTTP headers analysis
- `ports` - Port scanning
- `ssl` - SSL certificate check
- `directory` - Directory bruteforce
- `xss` - XSS vulnerability scan

## 📋 Examples

### Concurrent Scanning
1. **Tab 1**: WHOIS lookup on `google.com`
2. **Tab 2**: Subdomain scan on `facebook.com`
3. **Tab 3**: XSS scan on `testphp.vulnweb.com`

All running **simultaneously**!

### Command Line Examples
```bash
# Subdomain enumeration
python -m anujscan.cli -t google.com -m subdomain

# XSS vulnerability scan
python -m anujscan.cli -t testsite.com -m xss

# Port scanning
python -m anujscan.cli -t 192.168.1.1 -m ports
```

## 🔧 Configuration

### Environment Setup
No additional configuration required. All modules work out-of-the-box.

### Custom Wordlists
- Subdomain scanner uses built-in 2400+ wordlist
- Directory scanner includes common paths
- XSS scanner has 15+ payload variations

## 📊 Output Formats

### Subdomain Scanner Output
```
🔍 SUBDOMAIN ENUMERATION REPORT
══════════════════════════════════════════════════
🎯 Target Domain: google.com
📊 Total Tested: 2452 subdomains
✅ Found: 166 active subdomains

🟢 ACTIVE SUBDOMAINS (20 found):
   ✓ www.google.com - https://www.google.com
   ✓ mail.google.com - https://mail.google.com
   ...
```

### XSS Scanner Output
```
🔍 XSS VULNERABILITY SCAN REPORT
══════════════════════════════════════════════════
🎯 Target: testsite.com
📊 Payloads Tested: 15
🚨 Vulnerabilities Found: 2

🔴 VULNERABLE ENDPOINTS:
   ⚠️  VULNERABILITY DETECTED
   Parameter: search
   Payload: <script>alert('XSS')</script>
   ...
```

## 🛡️ Security Notice

**⚠️ IMPORTANT**: This tool is for **authorized testing only**. Users are responsible for compliance with applicable laws and regulations.

- Only test systems you own or have explicit permission to test
- Respect rate limits and avoid overwhelming target systems
- Follow responsible disclosure for any vulnerabilities found

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with PyQt6 for cross-platform GUI
- Inspired by various reconnaissance tools
- Community feedback and contributions

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/penbox/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/penbox/discussions)

---

**Made with ❤️ for the cybersecurity community**