; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{43DFA298-15C0-5EFE-BF5C-2F5F55F12BBB}
AppName=LED Soccer Advanced
AppVersion={#AppVersion}
AppVerName=LED Soccer Advanced {#AppVersion}
DefaultDirName={autopf}\LED Soccer Advanced
DefaultGroupName=LED Soccer Advanced
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDSoccerAdvancedSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDSoccerAdvanced.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDSoccerAdvanced\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Soccer Advanced"; Filename: "{app}\LEDSoccerAdvanced.exe"
Name: "{autodesktop}\LED Soccer Advanced"; Filename: "{app}\LEDSoccerAdvanced.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDSoccerAdvanced.exe"; Description: "&Play LED Soccer Advanced now"; Flags: nowait postinstall skipifsilent
