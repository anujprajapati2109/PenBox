#!/usr/bin/env python3
"""
PenBox - A Recon Toolkit
Command Line Interface
"""

import argparse
import sys
from anujscan.modules import whois_lookup, subdomain_scanner, http_headers, port_scanner, ssl_checker, dir_brute, xss_scanner

def main():
    parser = argparse.ArgumentParser(description="PenBox - A Recon Toolkit")
    parser.add_argument("--target", "-t", required=True, help="Target domain or IP")
    parser.add_argument("--module", "-m", required=True, 
                       choices=["whois", "subdomain", "headers", "ports", "ssl", "directory", "xss"],
                       help="Scan module to use")
    
    args = parser.parse_args()
    
    modules = {
        "whois": whois_lookup.run,
        "subdomain": subdomain_scanner.run,
        "headers": http_headers.run,
        "ports": port_scanner.run,
        "ssl": ssl_checker.run,
        "directory": dir_brute.run,
        "xss": xss_scanner.run
    }
    
    print(f"🚀 PenBox - Running {args.module} scan on {args.target}")
    print("=" * 50)
    
    try:
        result = modules[args.module](args.target)
        print(result)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()