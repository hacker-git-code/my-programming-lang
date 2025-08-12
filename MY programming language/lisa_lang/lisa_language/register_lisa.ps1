# Register .lisa extension with Windows

# Check for administrator privileges
if (-not ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Error "This script needs to be run as Administrator. Right-click the script and select 'Run as Administrator'."
    exit 1
}

# Check for Python installation
try {
    $pythonPath = (Get-Command python).Source
} catch {
    Write-Error "Python is not installed or not in PATH. Please install Python 3.8 or later."
    exit 1
}

# Get absolute path to lisa.py
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$lisaPath = Join-Path $scriptPath "lisa.py"

if (-not (Test-Path $lisaPath)) {
    Write-Error "Could not find lisa.py at $lisaPath"
    exit 1
}

try {
    # Create file type association
    New-Item -Path "HKCU:\Software\Classes\.lisa" -Force | Out-Null
    Set-ItemProperty -Path "HKCU:\Software\Classes\.lisa" -Name "(Default)" -Value "LisaFile"

    # Create file type
    New-Item -Path "HKCU:\Software\Classes\LisaFile" -Force | Out-Null
    Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile" -Name "(Default)" -Value "Lisa Language File"

    # Create command to run .lisa files
    New-Item -Path "HKCU:\Software\Classes\LisaFile\shell\open\command" -Force | Out-Null
    Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\shell\open\command" -Name "(Default)" -Value "`"$pythonPath`" `"$lisaPath`" `"%1`""

    # Add VS Code "Edit with VS Code" context menu
    $vscodePath = (Get-Command code -ErrorAction SilentlyContinue).Source
    if ($vscodePath) {
        New-Item -Path "HKCU:\Software\Classes\LisaFile\shell\Edit with VS Code\command" -Force | Out-Null
        Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\shell\Edit with VS Code\command" -Name "(Default)" -Value "`"$vscodePath`" `"%1`""
    }

    # Add icon
    $iconPath = Join-Path $scriptPath "lisa-extension\icon.png"
    if (Test-Path $iconPath) {
        New-Item -Path "HKCU:\Software\Classes\LisaFile\DefaultIcon" -Force | Out-Null
        Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\DefaultIcon" -Name "(Default)" -Value "`"$iconPath`""
    }

    Write-Host "Lisa file association has been registered successfully!" -ForegroundColor Green
    Write-Host "You can now:"
    Write-Host "- Double-click .lisa files to run them"
    Write-Host "- Right-click .lisa files and select 'Edit with VS Code' to edit them"
    Write-Host "- Use the Lisa VS Code extension for syntax highlighting and snippets"
} catch {
    Write-Error "An error occurred while registering Lisa file association: $_"
    exit 1
}
