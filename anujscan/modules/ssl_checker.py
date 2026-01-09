import ssl
import socket
import json
from datetime import datetime

def run(target):
    try:
        context = ssl.create_default_context()
        with socket.create_connection((target, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=target) as ssock:
                cert = ssock.getpeercert()
                cipher = ssock.cipher()
                version = ssock.version()
        
        # Parse dates
        not_before = datetime.strptime(cert['notBefore'], "%b %d %H:%M:%S %Y %Z")
        not_after = datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
        days_until_expiry = (not_after - datetime.now()).days
        
        # Extract subject info
        subject = dict(x[0] for x in cert['subject'])
        issuer = dict(x[0] for x in cert['issuer'])
        
        # Security assessment
        security_status = "🔒 Secure" if days_until_expiry > 30 else "⚠️ Expiring Soon" if days_until_expiry > 0 else "❌ Expired"
        
        result = f"""
══════════════════════════════════════════════════
🔒 SSL CERTIFICATE ANALYSIS
══════════════════════════════════════════════════
🎯 Target: {target}
📝 Subject: {subject.get('commonName', 'Unknown')}
🏢 Issuer: {issuer.get('organizationName', 'Unknown')}
🔐 SSL/TLS Version: {version}

📅 CERTIFICATE VALIDITY:
   Valid From: {str(not_before).split(' ')[0]}
   Valid Until: {str(not_after).split(' ')[0]}
   Days Until Expiry: {days_until_expiry}
   Status: {security_status}

🔐 SECURITY DETAILS:
   Cipher Suite: {cipher[0] if cipher else 'Unknown'}
   Key Exchange: {cipher[1] if cipher else 'Unknown'}
   Encryption: {cipher[2] if cipher else 'Unknown'}
"""
        
        # Subject Alternative Names
        san_list = cert.get('subjectAltName', [])
        if san_list:
            result += "\n🌐 SUBJECT ALTERNATIVE NAMES:\n"
            for san_type, san_value in san_list[:5]:  # Show first 5
                result += f"   • {san_value}\n"
        
        # Security recommendations
        result += "\n📝 SECURITY ASSESSMENT:\n"
        if days_until_expiry < 0:
            result += "   ❌ Certificate has EXPIRED - Immediate action required!\n"
        elif days_until_expiry < 30:
            result += "   ⚠️ Certificate expires soon - Plan renewal\n"
        else:
            result += "   ✅ Certificate is valid and secure\n"
        
        if version and 'TLSv1.3' in version:
            result += "   ✅ Using latest TLS 1.3 protocol\n"
        elif version and 'TLSv1.2' in version:
            result += "   ✓ Using secure TLS 1.2 protocol\n"
        else:
            result += "   ⚠️ Consider upgrading to TLS 1.2 or higher\n"
        
        result += "\n" + "═" * 50 + "\n"
        return result
        
    except Exception as e:
        return f"""
══════════════════════════════════════════════════
❌ SSL CERTIFICATE ERROR
══════════════════════════════════════════════════
🎯 Target: {target}
Error: {str(e)}

📝 Possible causes:
   • Target doesn't support HTTPS (port 443)
   • Invalid or self-signed certificate
   • Network connectivity issues
   • Firewall blocking SSL connections

💡 Try:
   • Check if target uses HTTP instead of HTTPS
   • Verify the domain name is correct
   • Test with a different target
══════════════════════════════════════════════════
"""
