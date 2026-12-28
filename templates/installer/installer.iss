; Inno Setup 6 script. Build with ISCC.exe.
; The @@...@@ placeholders are replaced by scripts/scaffold.py.

#ifndef AppName
#error AppName must be passed by build.ps1 from core/version.py
#endif
#define AppPublisher "@@APP_PUBLISHER@@"
#define AppURL "@@APP_URL@@"
#ifndef AppVersion
#error AppVersion must be passed by build.ps1 from core/version.py
#endif
#ifndef AppExeName
#error AppExeName must be passed by build.ps1 from core/version.py
#endif
#ifndef PrivilegesRequired
#error PrivilegesRequired must be passed by build.ps1 (admin or lowest)
#endif

[Setup]
AppId={{@@APP_ID@@}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}
AppUpdatesURL={#AppURL}
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
OutputDir=..\dist_installer
OutputBaseFilename={#AppName}-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired={#PrivilegesRequired}
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
UninstallDisplayIcon={app}\{#AppExeName}
ShowLanguageDialog=yes
; SetupIconFile=..\assets\icon.ico

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"
; Add more languages here. They must match the app's language codes.

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "removesettings"; Description: "Eliminar mis configuraciones y datos de usuario"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Portable one-file build:
Source: "..\dist\{#AppExeName}"; DestDir: "{app}"; Flags: ignoreversion
; Standalone build (comment the line above and uncomment this one):
; Source: "..\dist\{#AppExeName}.dist\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
; shellexec triggers UAC when the app requires administrator.
; Do not use runascurrentuser for an app with requireAdministrator: it causes error 740.
Filename: "{app}\{#AppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(AppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent shellexec

[UninstallDelete]
; No borramos {app} ciegamente: solo si queda vacía tras la desinstalación.
Type: dirifempty; Name: "{app}"
; Borramos configuraciones de usuario solo si el usuario marca el checkbox.
Type: filesandordirs; Name: "{userappdata}\{#AppName}"; Tasks: removesettings
