[Setup]
AppName=AnujScan Pro
AppVersion=2.0
AppPublisher=Anuj Prajapati
AppPublisherURL=https://github.com/anuj/anujscan-pro
AppSupportURL=https://github.com/anuj/anujscan-pro
AppUpdatesURL=https://github.com/anuj/anujscan-pro
DefaultDirName={autopf}\AnujScan Pro
DefaultGroupName=AnujScan Pro
AllowNoIcons=yes
LicenseFile=LICENSE
OutputDir=installer_output
OutputBaseFilename=AnujScanPro_Setup
; SetupIconFile=icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1

[Files]
Source: "anujscan\*"; DestDir: "{app}\anujscan"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "launch_gui.py"; DestDir: "{app}"; Flags: ignoreversion
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "LICENSE"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\AnujScan Pro"; Filename: "{app}\AnujScanPro.bat"
Name: "{group}\{cm:UninstallProgram,AnujScan Pro}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\AnujScan Pro"; Filename: "{app}\AnujScanPro.bat"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\AnujScan Pro"; Filename: "{app}\AnujScanPro.bat"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\install_dependencies.bat"; Description: "Install Python dependencies"; Flags: runhidden waituntilterminated
Filename: "{app}\AnujScanPro.bat"; Description: "{cm:LaunchProgram,AnujScan Pro}"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeSetup(): Boolean;
var
  ResultCode: Integer;
begin
  // Check if Python is installed
  if not Exec('python', '--version', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
  begin
    if MsgBox('Python is not installed on your system. AnujScan Pro requires Python 3.8 or higher.' + #13#10 + #13#10 + 
              'Would you like to download and install Python now?', mbConfirmation, MB_YESNO) = IDYES then
    begin
      ShellExec('open', 'https://www.python.org/downloads/', '', '', SW_SHOWNORMAL, ewNoWait, ResultCode);
      MsgBox('Please install Python and run this installer again.', mbInformation, MB_OK);
      Result := False;
    end
    else
      Result := False;
  end
  else
    Result := True;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    // Create launcher batch file
    SaveStringToFile(ExpandConstant('{app}\AnujScanPro.bat'), 
      '@echo off' + #13#10 +
      'title AnujScan Pro - Security Scanner' + #13#10 +
      'cd /d "%~dp0"' + #13#10 +
      'python launch_gui.py' + #13#10 +
      'pause', False);
    
    // Create dependency installer
    SaveStringToFile(ExpandConstant('{app}\install_dependencies.bat'),
      '@echo off' + #13#10 +
      'echo Installing AnujScan Pro dependencies...' + #13#10 +
      'cd /d "%~dp0"' + #13#10 +
      'pip install -r requirements.txt --quiet' + #13#10 +
      'echo Dependencies installed successfully!' + #13#10, False);
  end;
end;