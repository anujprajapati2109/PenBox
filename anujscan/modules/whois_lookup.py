import socket
import requests
import json

def run(target):
    try:
        # Get IP
        try:
            ip = socket.gethostbyname(target)
        except:
            ip = "Unable to resolve"
        
        # Get geo info
        geo = get_geo_info(ip) if ip != "Unable to resolve" else {}
        
        # Simple domain info without WHOIS dependency
        result = f"""
══════════════════════════════════════════════════
🌐 DOMAIN INFORMATION
══════════════════════════════════════════════════
🎯 Domain: {target}
📍 IP Address: {ip}
"""
        
        if geo:
            result += "\n🌍 GEOLOCATION:\n"
            result += f"   Country: {geo.get('Country', 'Unknown')}\n"
            result += f"   City: {geo.get('City', 'Unknown')}\n"
            result += f"   ISP: {geo.get('ISP', 'Unknown')}\n"
        
        # Try to get basic DNS info
        try:
            import dns.resolver
            ns_records = dns.resolver.resolve(target, 'NS')
            result += "\n🖥 NAME SERVERS:\n"
            for ns in ns_records:
                result += f"   • {str(ns)}\n"
        except:
            result += "\n📝 Note: Install dnspython for DNS records\n"
        
        result += "\n" + "═" * 50 + "\n"
        return result
        
    except Exception as e:
        return f"❌ WHOIS Error: {str(e)}"

def get_geo_info(ip):
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}", timeout=2)
        if r.status_code == 200:
            data = r.json()
            return {
                "Country": data.get('country', 'Unknown'),
                "City": data.get('city', 'Unknown'),
                "ISP": data.get('isp', 'Unknown')
            }
    except:
        pass
    return {}
