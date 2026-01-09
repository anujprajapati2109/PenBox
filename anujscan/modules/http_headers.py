import requests
import json

def run(target):
    try:
        if not target.startswith("http"):
            target = "http://" + target
        
        r = requests.get(target, timeout=3, allow_redirects=True)
        
        # Security headers analysis
        security_headers = {
            'X-Frame-Options': r.headers.get('X-Frame-Options', '❌ Missing'),
            'X-XSS-Protection': r.headers.get('X-XSS-Protection', '❌ Missing'),
            'X-Content-Type-Options': r.headers.get('X-Content-Type-Options', '❌ Missing'),
            'Strict-Transport-Security': r.headers.get('Strict-Transport-Security', '❌ Missing'),
            'Content-Security-Policy': r.headers.get('Content-Security-Policy', '❌ Missing'),
        }
        
        result = f"""
══════════════════════════════════════════════════
🌐 HTTP HEADERS ANALYSIS
══════════════════════════════════════════════════
🎯 Target: {target}
📊 Status Code: {r.status_code}
🖥 Server: {r.headers.get('Server', 'Unknown')}
📝 Content-Type: {r.headers.get('Content-Type', 'Unknown')}

🔒 SECURITY HEADERS ANALYSIS:
"""
        
        # Security assessment
        secure_count = sum(1 for v in security_headers.values() if '❌' not in v)
        total_headers = len(security_headers)
        security_score = f"{secure_count}/{total_headers}"
        
        if secure_count >= 4:
            security_status = "🟢 GOOD"
        elif secure_count >= 2:
            security_status = "🟡 MODERATE"
        else:
            security_status = "🔴 POOR"
        
        result += f"   Security Score: {security_score} - {security_status}\n\n"
        
        for header, value in security_headers.items():
            status = "✓" if '❌' not in value else "✗"
            result += f"   {status} {header}: {value}\n"
        
        # Important headers
        result += "\n📊 IMPORTANT HEADERS:\n"
        important = ['Date', 'Cache-Control', 'Set-Cookie', 'Content-Encoding']
        for header in important:
            if header in r.headers:
                value = r.headers[header][:50] + "..." if len(r.headers[header]) > 50 else r.headers[header]
                result += f"   • {header}: {value}\n"
        
        result += "\n📝 SECURITY RECOMMENDATIONS:\n"
        if '❌' in security_headers['X-Content-Type-Options']:
            result += "   ⚠️ Add X-Content-Type-Options: nosniff\n"
        if '❌' in security_headers['Strict-Transport-Security']:
            result += "   ⚠️ Add HSTS header for HTTPS security\n"
        if '❌' in security_headers['Content-Security-Policy']:
            result += "   ⚠️ Implement Content Security Policy\n"
        
        result += "\n" + "═" * 50 + "\n"
        return result
        
    except Exception as e:
        return f"""
══════════════════════════════════════════════════
❌ HTTP HEADERS ERROR
══════════════════════════════════════════════════
Error: {str(e)}

📝 Possible causes:
   • Target is not accessible
   • Network connectivity issues
   • Target blocks HTTP requests
══════════════════════════════════════════════════
"""
