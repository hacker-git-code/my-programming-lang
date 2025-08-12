# Associate .lisa files with Lisa interpreter
$pythonPath = (Get-Command python).Path
$lisaPath = Join-Path $PSScriptRoot "lisa.py"

# Create file type association
New-Item -Path "HKCU:\Software\Classes\.lisa" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Classes\.lisa" -Name "(Default)" -Value "LisaFile"

# Create file type
New-Item -Path "HKCU:\Software\Classes\LisaFile" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile" -Name "(Default)" -Value "Lisa Language File"

# Create icon for .lisa files (using Python's icon for now)
$pythonIcon = Join-Path (Split-Path $pythonPath) "DLLs\py.ico"
New-Item -Path "HKCU:\Software\Classes\LisaFile\DefaultIcon" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\DefaultIcon" -Name "(Default)" -Value "`"$pythonIcon`""

# Create command to run .lisa files
New-Item -Path "HKCU:\Software\Classes\LisaFile\shell\open\command" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\shell\open\command" -Name "(Default)" -Value "`"$pythonPath`" `"$lisaPath`" `"%1`""

# Add "Edit with VS Code" context menu
New-Item -Path "HKCU:\Software\Classes\LisaFile\shell\Edit with VS Code\command" -Force | Out-Null
$vscodePath = (Get-Command code -ErrorAction SilentlyContinue).Path
if ($vscodePath) {
    Set-ItemProperty -Path "HKCU:\Software\Classes\LisaFile\shell\Edit with VS Code\command" -Name "(Default)" -Value "`"$vscodePath`" `"%1`""
}

# Create VS Code workspace settings
$vscodePath = "$PSScriptRoot\.vscode"
if (-not (Test-Path $vscodePath)) {
    New-Item -ItemType Directory -Path $vscodePath -Force | Out-Null
}

$settings = @{
    "files.associations" = @{
        "*.lisa" = "lisa"
    }
    "[lisa]" = @{
        "editor.tabSize" = 4
        "editor.insertSpaces" = $true
        "editor.detectIndentation" = $true
        "editor.wordBasedSuggestions" = $true
    }
} | ConvertTo-Json -Depth 10

Set-Content -Path "$vscodePath\settings.json" -Value $settings

Write-Host "Lisa file association has been set up successfully!"
Write-Host "You can now:"
Write-Host "1. Double-click .lisa files to run them"
Write-Host "2. Right-click .lisa files to edit them in VS Code"
Write-Host "3. Use Lisa syntax highlighting in VS Code"
