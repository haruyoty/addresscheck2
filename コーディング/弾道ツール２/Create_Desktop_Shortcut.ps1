# Golf Trajectory Tool - Desktop Shortcut Creator
# PowerShellスクリプト：デスクトップショートカットを作成

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " 🏌️ Golf Trajectory Tool Setup 🏌️" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 現在のディレクトリを取得
$currentDir = Get-Location
$batFile = Join-Path $currentDir "Golf_Desktop_App.bat"

Write-Host "Setting up desktop shortcut..." -ForegroundColor Green
Write-Host "Source: $batFile" -ForegroundColor Gray

# デスクトップパスを取得
$desktop = [System.Environment]::GetFolderPath([System.Environment+SpecialFolder]::Desktop)
$shortcutPath = Join-Path $desktop "Golf Trajectory Tool.lnk"

Write-Host "Desktop: $desktop" -ForegroundColor Gray
Write-Host ""

# BATファイルが存在するか確認
if (-Not (Test-Path $batFile)) {
    Write-Host "❌ Error: Golf_Desktop_App.bat not found!" -ForegroundColor Red
    Write-Host "Please make sure you're in the correct directory." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# ショートカット作成
try {
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut($shortcutPath)
    $shortcut.TargetPath = $batFile
    $shortcut.WorkingDirectory = $currentDir
    $shortcut.IconLocation = "shell32.dll,137"  # ゴルフボールアイコン風
    $shortcut.Description = "Golf Trajectory Tool - Create beautiful golf ball trajectories"
    $shortcut.Save()
    
    Write-Host "✅ SUCCESS!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Desktop shortcut created: Golf Trajectory Tool" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "🎯 How to use:" -ForegroundColor Cyan
    Write-Host "  1. Double-click the desktop shortcut" -ForegroundColor White
    Write-Host "  2. Wait for golf trajectory images to be created" -ForegroundColor White
    Write-Host "  3. Folder will open automatically with results" -ForegroundColor White
    Write-Host ""
    Write-Host "📁 Output files:" -ForegroundColor Cyan
    Write-Host "  • golf_standard_shot.png (Standard trajectory)" -ForegroundColor White
    Write-Host "  • golf_high_shot.png (High trajectory)" -ForegroundColor White
    Write-Host "  • golf_low_shot.png (Low trajectory)" -ForegroundColor White
    Write-Host ""
    Write-Host "Ready to use! Check your desktop for the new shortcut." -ForegroundColor Green
    
} catch {
    Write-Host "❌ Failed to create shortcut: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host ""
    Write-Host "Manual setup instructions:" -ForegroundColor Yellow
    Write-Host "1. Right-click on desktop → New → Shortcut" -ForegroundColor White
    Write-Host "2. Target: $batFile" -ForegroundColor White
    Write-Host "3. Name: Golf Trajectory Tool" -ForegroundColor White
}

Write-Host ""
Write-Host "Press Enter to continue..."
Read-Host