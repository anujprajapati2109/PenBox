import requests
import json
from concurrent.futures import ThreadPoolExecutor

def run(target):
    # Extended wordlist
    wordlist = [
        "admin", "login", "dashboard", "test", "backup", "config", "api", "uploads",
        "images", "css", "js", "assets", "files", "docs", "download", "temp",
        "cache", "logs", "wp-admin", "wp-content", "phpmyadmin", "mysql",
        "database", "db", "sql", "ftp", "mail", "email", "user", "users",
        "account", "accounts", "profile", "settings", "help", "support",
        "contact", "about", "info", "news", "blog", "forum", "shop", "store"
    ]
    
    found_dirs = []
    
    if not target.startswith("http"):
        target = "http://" + target
    
    def check_directory(word):
        url = f"{target}/{word}"
        try:
            r = requests.get(url, timeout=1, allow_redirects=False)
            if r.status_code in [200, 301, 302, 403]:
                status_emoji = {
                    200: "🟢",  # Green for OK
                    301: "🟡",  # Yellow for redirect
                    302: "🟡",  # Yellow for redirect
                    403: "🔴"   # Red for forbidden
                }
                found_dirs.append({
                    "url": url,
                    "status": r.status_code,
                    "size": len(r.content),
                    "emoji": status_emoji.get(r.status_code, "🔵")
                })
        except:
            pass
    
    # Use threading for faster scanning
    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(check_directory, wordlist)
    
    if found_dirs:
        sorted_dirs = sorted(found_dirs, key=lambda x: x['status'])
        
        # Categorize by status
        accessible = [d for d in sorted_dirs if d['status'] == 200]
        redirects = [d for d in sorted_dirs if d['status'] in [301, 302]]
        forbidden = [d for d in sorted_dirs if d['status'] == 403]
        
        result = f"""
══════════════════════════════════════════════════
📁 DIRECTORY ENUMERATION RESULTS
══════════════════════════════════════════════════
🎯 Target: {target}
📊 Directories Tested: {len(wordlist)}
✅ Directories Found: {len(found_dirs)}

🟢 ACCESSIBLE DIRECTORIES ({len(accessible)} found):
"""
        
        for dir_info in accessible:
            result += f"   ✓ {dir_info['url']} (Size: {dir_info['size']} bytes)\n"
        
        if redirects:
            result += f"\n🟡 REDIRECTING DIRECTORIES ({len(redirects)} found):\n"
            for dir_info in redirects:
                result += f"   ➤ {dir_info['url']} (Status: {dir_info['status']})\n"
        
        if forbidden:
            result += f"\n🔴 FORBIDDEN DIRECTORIES ({len(forbidden)} found):\n"
            for dir_info in forbidden:
                result += f"   ✗ {dir_info['url']} (Access Denied)\n"
        
        result += "\n📝 SECURITY NOTES:\n"
        result += "   ✓ Accessible directories may contain sensitive files\n"
        result += "   ➤ Redirects might lead to login pages or admin panels\n"
        result += "   ✗ Forbidden directories exist but are protected\n"
        
        result += "\n" + "═" * 50 + "\n"
        return result
    else:
        return f"""
══════════════════════════════════════════════════
📁 DIRECTORY ENUMERATION RESULTS
══════════════════════════════════════════════════
🎯 Target: {target}
📊 Directories Tested: {len(wordlist)}
❌ Result: No accessible directories found

📝 This could mean:
   • Target has strong directory protection
   • Custom directory structure (not using common names)
   • Web server configured to hide directories
   • Target is not a web server

💡 Try:
   • Use specialized tools like Gobuster or Dirbuster
   • Try different wordlists
   • Check robots.txt for hidden paths
══════════════════════════════════════════════════
"""
