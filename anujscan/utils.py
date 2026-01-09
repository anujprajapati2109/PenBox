# utils.py

import os
import time
import logging
from yaspin import yaspin
from colorama import Fore, Style, init

# Initialize colorama for Windows support
init(autoreset=True)

# Setup basic logger
logger = logging.getLogger("AnujScanPro")
logger.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)


def print_banner():
    banner = f"""
{Fore.CYAN}
     ___           ___           ___            ___         ___     
    /\\  \\         /\\__\\         /\\__\\          /\\  \\       /\\  \\    
   /::\\  \\       /::|  |       /:/  /          \\:\\  \\     /::\\  \\   
  /:/\\:\\  \\     /:|:|  |      /:/  /       ___ /::\\__\\   /:/\\ \\  \\  
 /::\\~\\:\\  \\   /:/|:|  |__   /:/  /  ___  /\\  /:/\\/__/  _\\:\\~\\ \\  \\ 
/:/\\:\\ \\:\\__\\ /:/ |:| /\\__\\ /:/__/  /\\__\\ \\:\\/:/  /    /\\ \\:\\ \\ \\__\\
\\/__\\:\\/:/  / \\/__|:|/:/  / \\:\\  \\ /:/  /  \\::/  /     \\:\\ \\:\\ \\/__/
     \\::/  /      |:/:/  /   \\:\\  /:/  /    \\/__/       \\:\\ \\:\\__\\  
     /:/  /       |::/  /     \\:\\/:/  /                  \\:\\/:/  /  
    /:/  /        /:/  /       \\::/  /                    \\::/  /   
    \\/__/         \\/__/         \\/__/                      \\/__/    
{Style.RESET_ALL}
    """
    print(banner)
    print(f"{Fore.YELLOW}🚀 AnujScan Pro - Recon Toolkit CLI 🚀{Style.RESET_ALL}\n")


def save_to_file(filename, data):
    """Save output data to a file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(data)
        logger.info(f"Result saved to: {filename}")
    except Exception as e:
        logger.error(f"Failed to save result: {e}")


def run_with_spinner(func, *args, message="Scanning...", **kwargs):
    """Run a function with a spinner."""
    result = None
    with yaspin(text=message, color="cyan") as spinner:
        try:
            result = func(*args, **kwargs)
            spinner.ok("✔")
        except Exception as e:
            spinner.fail("✖")
            logger.error(f"Error: {e}")
    return result


def ask_to_save_result(result_text):
    """Prompt user to save result to file."""
    save = input("💾 Save result to file? (y/n): ").strip().lower()
    if save == 'y':
        filename = input("📁 Enter filename (with .txt): ").strip()
        if not filename.endswith('.txt'):
            filename += '.txt'
        save_to_file(filename, result_text)
