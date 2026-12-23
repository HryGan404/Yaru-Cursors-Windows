param([switch]$NoUI)
$ErrorActionPreference = 'Stop'
$dest = Join-Path $env:LOCALAPPDATA 'Yaru-Cursors-Windows'
$key = 'HKCU:\Control Panel\Cursors\Schemes'
$scheme = 'Yaru (Windows)'
if ($dest.Contains(',')) { throw 'Windows scheme paths cannot contain commas.' }
$files = @(Get-Content -LiteralPath "$PSScriptRoot\scheme.txt")
if ($files.Count -ne 15) { throw 'Expected 15 cursors.' }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$paths = foreach ($file in $files) {
    if ($file -notmatch '^[a-zA-Z0-9_-]+\.(cur|ani)$') { throw 'Invalid cursor name' }
    $target = Join-Path $dest $file
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot $file) -Destination $target -Force
    $target
}
if (!(Test-Path $key)) { New-Item -Path $key | Out-Null }
$value = ($paths + @("$env:windir\Cursors\aero_pin.cur", "$env:windir\Cursors\aero_person.cur")) -join ','
New-ItemProperty -Path $key -Name $scheme -Value $value -PropertyType String -Force | Out-Null
Write-Host 'Select Yaru (Windows) in Mouse Properties > Pointers and click Apply.'
if (!$NoUI) { Start-Process control.exe -ArgumentList 'main.cpl,,1' }
