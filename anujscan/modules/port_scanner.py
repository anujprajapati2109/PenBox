import socket
import threading
import json
from concurrent.futures import ThreadPoolExecutor

def run(target):
    # Extended port list with services
    ports = {
        21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
        80: 'HTTP', 110: 'POP3', 135: 'RPC', 139: 'NetBIOS', 143: 'IMAP',
        443: 'HTTPS', 445: 'SMB', 993: 'IMAPS', 995: 'POP3S', 1433: 'MSSQL',
        3306: 'MySQL', 3389: 'RDP', 5432: 'PostgreSQL', 5900: 'VNC', 8080: 'HTTP-Alt',
        8443: 'HTTPS-Alt', 9090: 'HTTP-Proxy', 27017: 'MongoDB'
    }
    
    open_ports = []
    
    def scan_port(port):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            if s.connect_ex((target, port)) == 0:
                service = ports.get(port, 'Unknown')
                open_ports.append({'port': port, 'service': service})
            s.close()
        except:
            pass
    
    # Use threading for faster scanning
    with ThreadPoolExecutor(max_workers=50) as executor:
        executor.map(scan_port, ports.keys())
    
    if open_ports:
        sorted_ports = sorted(open_ports, key=lambda x: x['port'])
        
        result = f"""
══════════════════════════════════════════════════
🚪 PORT SCAN RESULTS
══════════════════════════════════════════════════
🎯 Target: {target}
📊 Ports Scanned: {len(ports)}
✅ Open Ports: {len(open_ports)}

🟢 OPEN PORTS & SERVICES:
"""
        
        for port_info in sorted_ports:
            port = port_info['port']
            service = port_info['service']
            
            # Add security warnings for dangerous ports
            warning = ""
            if port in [21, 23, 135, 139, 445]:
                warning = " ⚠️ HIGH RISK"
            elif port in [22, 3389]:
                warning = " 🔐 SECURE ACCESS"
            elif port in [80, 443, 8080]:
                warning = " 🌐 WEB SERVICE"
            
            result += f"   • Port {port:>5} - {service:<15} {warning}\n"
        
        result += "\n📝 SECURITY NOTES:\n"
        result += "   ⚠️  HIGH RISK ports may be vulnerable to attacks\n"
        result += "   🔐 SECURE ACCESS ports require authentication\n"
        result += "   🌐 WEB SERVICE ports host websites/applications\n"
        result += "\n" + "═" * 50 + "\n"
        
        return result
    else:
        return f"""
══════════════════════════════════════════════════
🚪 PORT SCAN RESULTS
══════════════════════════════════════════════════
🎯 Target: {target}
📊 Ports Scanned: {len(ports)}
❌ Result: No open ports detected

📝 This could mean:
   • Target has a firewall blocking connections
   • Services are running on non-standard ports
   • Target is not accessible from your network
══════════════════════════════════════════════════
"""
