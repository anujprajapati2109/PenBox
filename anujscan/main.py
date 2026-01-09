# anujscan/__main__.py

import sys

def main():
    try:
        from anujscan.cli_main import main as cli_main
        cli_main()
    except Exception as e:
        print(f"[!] Failed to launch CLI: {e}")

if __name__ == "__main__":
    main()
