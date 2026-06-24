[Setup]
AppName=MoneyWise
AppVersion=1.0
DefaultDirName={autopf}\MoneyWise
DefaultGroupName=MoneyWise
OutputBaseFilename=MoneyWise_Setup
Compression=lzma
SolidCompression=yes
OutputDir=F:\Samsung solve for tomorrow\Bài làm của tôi\MoneyWise_Project\Setup_Output

[Files]
; Thay đường dẫn dưới đây bằng đường dẫn folder dist\MoneyWise trên máy bạn
Source: "F:\Samsung solve for tomorrow\Bài làm của tôi\MoneyWise_Project\dist\MoneyWise\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\MoneyWise"; Filename: "{app}\MoneyWise.exe"
Name: "{autodesktop}\MoneyWise"; Filename: "{app}\MoneyWise.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Tạo shortcut trên màn hình Desktop"; GroupDescription: "Additional icons:"