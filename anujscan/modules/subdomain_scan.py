import requests

def run(domain):
    subdomains = ['www', 'mail', 'ftp', 'test', 'dev']
    found = []

    for sub in subdomains:
        url = f"http://{sub}.{domain}"
        try:
            response = requests.get(url, timeout=2)
            found.append(url)
        except requests.RequestException:
            continue

    if found:
        return "[*] Found Subdomains:\n" + "\n".join(found)
    else:
        return "[!] No subdomains found."
