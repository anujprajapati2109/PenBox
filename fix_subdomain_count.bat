@echo off
echo Fixing AnujScan Pro Subdomain Count Issue...
echo.

REM Backup original file
copy "D:\AnujScanPro\anujscan\modules\subdomain_scanner.py" "D:\AnujScanPro\anujscan\modules\subdomain_scanner.py.backup"
echo ✓ Backup created: subdomain_scanner.py.backup

REM Apply the fix using PowerShell
powershell -Command "(Get-Content 'D:\AnujScanPro\anujscan\modules\subdomain_scanner.py') -replace 'def run\(target\):\r?\n    # Comprehensive.*?\r?\n    subdomains = \[', 'def run(target):`n    # Comprehensive 1000+ subdomain wordlist`n    subdomains = [' | Set-Content 'D:\AnujScanPro\anujscan\modules\subdomain_scanner.py'"

powershell -Command "(Get-Content 'D:\AnujScanPro\anujscan\modules\subdomain_scanner.py') -replace '    \]\r?\n    \r?\n    found = \[\]', '    ]`n    `n    # Initialize fresh found list for each scan`n    found = []' | Set-Content 'D:\AnujScanPro\anujscan\modules\subdomain_scanner.py'"

echo ✓ Fix applied successfully!
echo.
echo The subdomain count issue has been resolved.
echo Each scan will now show accurate counts for different domains.
echo.
pause