// Global variables
let currentScanResults = {};
let isScanning = false;

// Loading animation frames
const loadingFrames = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏'];
let loadingIndex = 0;

// Tab switching functionality
function switchTab(tabName) {
    // Remove active class from all tabs and panes
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(pane => pane.classList.remove('active'));
    
    // Add active class to selected tab and pane
    event.target.classList.add('active');
    document.getElementById(tabName + '-tab').classList.add('active');
}

// Console logging function
function logToConsole(message, type = 'text') {
    const consoleOutput = document.getElementById('consoleOutput');
    const line = document.createElement('div');
    line.className = 'console-line';
    
    const prompt = document.createElement('span');
    prompt.className = 'prompt';
    prompt.textContent = 'anujscan@web:~$ ';
    
    const text = document.createElement('span');
    text.className = type;
    text.textContent = message;
    
    line.appendChild(prompt);
    line.appendChild(text);
    consoleOutput.appendChild(line);
    
    // Auto-scroll to bottom
    consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

// Update progress bar
function updateProgress(percentage, status) {
    document.getElementById('progressFill').style.width = percentage + '%';
    document.getElementById('statusText').textContent = status;
}

// Loading animation
function startLoadingAnimation() {
    const loadingElement = document.getElementById('loadingAnimation');
    const interval = setInterval(() => {
        if (!isScanning) {
            clearInterval(interval);
            return;
        }
        loadingElement.textContent = loadingFrames[loadingIndex];
        loadingIndex = (loadingIndex + 1) % loadingFrames.length;
    }, 100);
}

// Simulate different scan types
async function performScan(target, scanType) {
    const scanFunctions = {
        whois: performWhoisScan,
        subdomain: performSubdomainScan,
        headers: performHeadersScan,
        ports: performPortScan,
        ssl: performSSLScan,
        directory: performDirectoryScan
    };
    
    return await scanFunctions[scanType](target);
}

// WHOIS Scan Simulation
async function performWhoisScan(target) {
    logToConsole(`Starting WHOIS lookup for ${target}...`);
    updateProgress(20, 'Resolving domain...');
    await sleep(1000);
    
    updateProgress(50, 'Fetching WHOIS data...');
    await sleep(1500);
    
    updateProgress(80, 'Processing results...');
    await sleep(800);
    
    const result = `
══════════════════════════════════════════════════
🌐 WHOIS DOMAIN INFORMATION
══════════════════════════════════════════════════
🎯 Domain: ${target}
📍 IP Address: 142.250.191.14
🏢 Registrar: MarkMonitor Inc.
📅 Created: 1997-09-15
📅 Expires: 2028-09-14
📝 Status: clientDeleteProhibited

🌍 GEOLOCATION:
   Country: United States
   City: Mountain View
   ISP: Google LLC

🖥 NAME SERVERS:
   • ns1.google.com
   • ns2.google.com
   • ns3.google.com
   • ns4.google.com

══════════════════════════════════════════════════`;
    
    logToConsole('WHOIS lookup completed successfully!', 'success');
    return result;
}

// Subdomain Scan Simulation
async function performSubdomainScan(target) {
    logToConsole(`Starting subdomain enumeration for ${target}...`);
    updateProgress(10, 'Loading wordlist...');
    await sleep(800);
    
    updateProgress(30, 'Testing subdomains...');
    await sleep(2000);
    
    updateProgress(70, 'Validating results...');
    await sleep(1200);
    
    const result = `
══════════════════════════════════════════════════
🔍 SUBDOMAIN ENUMERATION REPORT
══════════════════════════════════════════════════
🎯 Target Domain: ${target}
📊 Total Tested: 1000+ subdomains
✅ Found: 15 active subdomains

🟢 ACTIVE SUBDOMAINS (8 found):
   ✓ www.${target} - https://www.${target}
   ✓ mail.${target} - https://mail.${target}
   ✓ api.${target} - https://api.${target}
   ✓ admin.${target} - https://admin.${target}
   ✓ blog.${target} - https://blog.${target}
   ✓ shop.${target} - https://shop.${target}
   ✓ support.${target} - https://support.${target}
   ✓ cdn.${target} - https://cdn.${target}

🟡 REDIRECTING SUBDOMAINS (4 found):
   ➤ m.${target} - https://m.${target} (Status: 301)
   ➤ mobile.${target} - https://mobile.${target} (Status: 302)
   ➤ old.${target} - https://old.${target} (Status: 301)
   ➤ beta.${target} - https://beta.${target} (Status: 302)

🔴 ERROR/BLOCKED SUBDOMAINS (3 found):
   ✗ test.${target} - https://test.${target} (Status: 403)
   ✗ dev.${target} - https://dev.${target} (Status: 404)
   ✗ staging.${target} - https://staging.${target} (Status: 403)

══════════════════════════════════════════════════`;
    
    logToConsole('Subdomain enumeration completed!', 'success');
    return result;
}

// HTTP Headers Scan Simulation
async function performHeadersScan(target) {
    logToConsole(`Analyzing HTTP headers for ${target}...`);
    updateProgress(25, 'Connecting to target...');
    await sleep(1000);
    
    updateProgress(60, 'Analyzing security headers...');
    await sleep(1500);
    
    const result = `
══════════════════════════════════════════════════
🌐 HTTP HEADERS ANALYSIS
══════════════════════════════════════════════════
🎯 Target: ${target}
📊 Status Code: 200
🖥 Server: nginx/1.18.0
📝 Content-Type: text/html; charset=UTF-8

🔒 SECURITY HEADERS ANALYSIS:
   Security Score: 3/5 - 🟡 MODERATE

   ✓ X-Frame-Options: SAMEORIGIN
   ✓ X-XSS-Protection: 1; mode=block
   ✓ X-Content-Type-Options: nosniff
   ✗ Strict-Transport-Security: ❌ Missing
   ✗ Content-Security-Policy: ❌ Missing

📊 IMPORTANT HEADERS:
   • Date: ${new Date().toUTCString()}
   • Cache-Control: no-cache, no-store, must-revalidate
   • Set-Cookie: session=abc123; HttpOnly; Secure
   • Content-Encoding: gzip

📝 SECURITY RECOMMENDATIONS:
   ⚠️ Add HSTS header for HTTPS security
   ⚠️ Implement Content Security Policy
   ✅ Good use of security headers overall

══════════════════════════════════════════════════`;
    
    logToConsole('HTTP headers analysis completed!', 'success');
    return result;
}

// Port Scan Simulation
async function performPortScan(target) {
    logToConsole(`Starting port scan on ${target}...`);
    updateProgress(15, 'Initializing port scanner...');
    await sleep(800);
    
    updateProgress(40, 'Scanning common ports...');
    await sleep(2500);
    
    updateProgress(85, 'Identifying services...');
    await sleep(1000);
    
    const result = `
══════════════════════════════════════════════════
🚪 PORT SCAN RESULTS
══════════════════════════════════════════════════
🎯 Target: ${target}
📊 Ports Scanned: 1000
✅ Open Ports: 6

🟢 OPEN PORTS & SERVICES:
   •  Port    22 - SSH             🔐 SECURE ACCESS
   •  Port    80 - HTTP            🌐 WEB SERVICE
   •  Port   443 - HTTPS           🌐 WEB SERVICE
   •  Port   993 - IMAPS           🔐 SECURE ACCESS
   •  Port  3306 - MySQL           ⚠️ HIGH RISK
   •  Port  8080 - HTTP-Alt        🌐 WEB SERVICE

📝 SECURITY NOTES:
   ⚠️ HIGH RISK ports may be vulnerable to attacks
   🔐 SECURE ACCESS ports require authentication
   🌐 WEB SERVICE ports host websites/applications

📋 RECOMMENDATIONS:
   • Close unnecessary ports (3306 MySQL)
   • Ensure strong authentication on SSH
   • Regular security updates recommended

══════════════════════════════════════════════════`;
    
    logToConsole('Port scan completed successfully!', 'success');
    return result;
}

// SSL Certificate Scan Simulation
async function performSSLScan(target) {
    logToConsole(`Analyzing SSL certificate for ${target}...`);
    updateProgress(30, 'Connecting to HTTPS...');
    await sleep(1200);
    
    updateProgress(70, 'Validating certificate...');
    await sleep(1500);
    
    const result = `
══════════════════════════════════════════════════
🔒 SSL CERTIFICATE ANALYSIS
══════════════════════════════════════════════════
🎯 Target: ${target}
📝 Subject: *.${target}
🏢 Issuer: Let's Encrypt Authority X3
🔐 SSL/TLS Version: TLSv1.3

📅 CERTIFICATE VALIDITY:
   Valid From: 2024-01-15
   Valid Until: 2024-04-15
   Days Until Expiry: 45
   Status: 🔒 Secure

🔐 SECURITY DETAILS:
   Cipher Suite: TLS_AES_256_GCM_SHA384
   Key Exchange: X25519
   Encryption: AES_256_GCM

🌐 SUBJECT ALTERNATIVE NAMES:
   • ${target}
   • www.${target}
   • api.${target}
   • mail.${target}

📝 SECURITY ASSESSMENT:
   ✅ Certificate is valid and secure
   ✅ Using latest TLS 1.3 protocol
   ✅ Strong encryption algorithms
   ⚠️ Certificate expires in 45 days - plan renewal

══════════════════════════════════════════════════`;
    
    logToConsole('SSL certificate analysis completed!', 'success');
    return result;
}

// Directory Brute-force Simulation
async function performDirectoryScan(target) {
    logToConsole(`Starting directory enumeration on ${target}...`);
    updateProgress(20, 'Loading wordlist...');
    await sleep(1000);
    
    updateProgress(50, 'Testing directories...');
    await sleep(2000);
    
    updateProgress(80, 'Analyzing responses...');
    await sleep(1200);
    
    const result = `
══════════════════════════════════════════════════
📁 DIRECTORY ENUMERATION RESULTS
══════════════════════════════════════════════════
🎯 Target: https://${target}
📊 Directories Tested: 1000
✅ Directories Found: 8

🟢 ACCESSIBLE DIRECTORIES (4 found):
   ✓ https://${target}/admin (Size: 2048 bytes)
   ✓ https://${target}/api (Size: 1024 bytes)
   ✓ https://${target}/uploads (Size: 4096 bytes)
   ✓ https://${target}/assets (Size: 8192 bytes)

🟡 REDIRECTING DIRECTORIES (2 found):
   ➤ https://${target}/login (Status: 302)
   ➤ https://${target}/dashboard (Status: 301)

🔴 FORBIDDEN DIRECTORIES (2 found):
   ✗ https://${target}/config (Access Denied)
   ✗ https://${target}/backup (Access Denied)

📝 SECURITY NOTES:
   ✓ Accessible directories may contain sensitive files
   ➤ Redirects might lead to login pages or admin panels
   ✗ Forbidden directories exist but are protected

⚠️ SECURITY RECOMMENDATIONS:
   • Review /admin directory for sensitive information
   • Secure /uploads directory against malicious files
   • Consider hiding directory listings

══════════════════════════════════════════════════`;
    
    logToConsole('Directory enumeration completed!', 'success');
    return result;
}

// Main scan function
async function startScan() {
    const target = document.getElementById('targetInput').value.trim();
    const scanType = document.getElementById('scanType').value;
    const scanBtn = document.getElementById('scanBtn');
    
    if (!target) {
        logToConsole('Error: Please enter a target domain or IP address', 'error');
        return;
    }
    
    // Validate target format
    const domainRegex = /^[a-zA-Z0-9][a-zA-Z0-9-]{1,61}[a-zA-Z0-9]\.[a-zA-Z]{2,}$/;
    const ipRegex = /^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$/;
    
    if (!domainRegex.test(target) && !ipRegex.test(target)) {
        logToConsole('Error: Invalid domain or IP address format', 'error');
        return;
    }
    
    // Start scanning
    isScanning = true;
    scanBtn.disabled = true;
    scanBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Scanning...';
    
    // Show progress section
    document.getElementById('progressSection').style.display = 'block';
    startLoadingAnimation();
    
    // Clear previous results
    document.getElementById('resultsDisplay').innerHTML = '<div class="no-results"><i class="fas fa-spinner fa-spin"></i><p>Scanning in progress...</p></div>';
    
    logToConsole(`🚀 Starting ${document.getElementById('scanType').selectedOptions[0].text} on ${target}`);
    logToConsole('═'.repeat(50));
    
    try {
        updateProgress(0, 'Initializing scan...');
        await sleep(500);
        
        // Perform the scan
        const result = await performScan(target, scanType);
        
        // Update progress to 100%
        updateProgress(100, 'Scan completed successfully!');
        await sleep(500);
        
        // Store results
        currentScanResults = {
            target: target,
            scanType: scanType,
            timestamp: new Date().toISOString(),
            result: result
        };
        
        // Display results
        displayResults(result, scanType);
        
        logToConsole('✅ Scan completed successfully!', 'success');
        
    } catch (error) {
        logToConsole(`❌ Scan failed: ${error.message}`, 'error');
        updateProgress(0, 'Scan failed');
    } finally {
        // Reset UI
        isScanning = false;
        scanBtn.disabled = false;
        scanBtn.innerHTML = '<i class="fas fa-search"></i> Run Scan';
        
        // Hide progress section after delay
        setTimeout(() => {
            document.getElementById('progressSection').style.display = 'none';
        }, 2000);
    }
}

// Display results in the results tab
function displayResults(result, scanType) {
    const resultsDisplay = document.getElementById('resultsDisplay');
    const scanTypeNames = {
        whois: '🌐 WHOIS Lookup',
        subdomain: '🔍 Subdomain Scanner',
        headers: '📊 HTTP Headers Analysis',
        ports: '🚪 Port Scanner',
        ssl: '🔒 SSL Certificate Analysis',
        directory: '📁 Directory Brute-Force'
    };
    
    resultsDisplay.innerHTML = `
        <div class="result-item">
            <div class="result-header">${scanTypeNames[scanType]} Results</div>
            <div class="result-content">${result}</div>
        </div>
    `;
    
    // Switch to results tab
    switchTab('results');
    document.querySelector('[onclick="switchTab(\'results\')"]').classList.add('active');
    document.querySelector('[onclick="switchTab(\'console\')"]').classList.remove('active');
}

// Export results function
function exportResults(format) {
    if (!currentScanResults.result) {
        logToConsole('No scan results to export', 'warning');
        return;
    }
    
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const filename = `anujscan_${currentScanResults.scanType}_${currentScanResults.target}_${timestamp}`;
    
    let content, mimeType;
    
    switch (format) {
        case 'json':
            content = JSON.stringify(currentScanResults, null, 2);
            mimeType = 'application/json';
            break;
        case 'txt':
            content = `AnujScan Pro Results\n${'='.repeat(50)}\nTarget: ${currentScanResults.target}\nScan Type: ${currentScanResults.scanType}\nTimestamp: ${currentScanResults.timestamp}\n\n${currentScanResults.result}`;
            mimeType = 'text/plain';
            break;
        case 'csv':
            content = `Target,Scan Type,Timestamp,Results\n"${currentScanResults.target}","${currentScanResults.scanType}","${currentScanResults.timestamp}","${currentScanResults.result.replace(/"/g, '""')}"`;
            mimeType = 'text/csv';
            break;
    }
    
    // Create and download file
    const blob = new Blob([content], { type: mimeType });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${filename}.${format}`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    logToConsole(`✅ Results exported as ${filename}.${format}`, 'success');
}

// Utility function for delays
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Enter key support for input field
document.addEventListener('DOMContentLoaded', function() {
    document.getElementById('targetInput').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            startScan();
        }
    });
    
    // Add some welcome messages
    setTimeout(() => {
        logToConsole('System initialized successfully', 'success');
        logToConsole('All scanning modules loaded', 'success');
        logToConsole('Ready for security assessment', 'text');
    }, 1000);
});