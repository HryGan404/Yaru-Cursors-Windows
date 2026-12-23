$ErrorActionPreference = 'Stop'
$dest = Join-Path $env:LOCALAPPDATA 'Yaru-Cursors-Windows'
$key = 'HKCU:\Control Panel\Cursors'
$scheme = 'Yaru (Windows)'
$current = Get-Item $key
if ($current.GetValue('') -eq $scheme) {
    throw 'Apply a different mouse scheme before uninstalling.'
}
foreach ($name in $current.GetValueNames()) {
    if (([string]$current.GetValue($name)).StartsWith("$dest\", [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Apply a different mouse scheme before uninstalling.'
    }
}
if ((Test-Path "$key\Schemes") -and ((Get-Item "$key\Schemes").GetValueNames() -contains $scheme)) {
    Remove-ItemProperty -Path "$key\Schemes" -Name $scheme
}
foreach ($file in Get-Content -LiteralPath "$PSScriptRoot\scheme.txt") {
    if ($file -notmatch '^[a-zA-Z0-9_-]+\.(cur|ani)$') { throw 'Invalid cursor name' }
    $target = Join-Path $dest $file
    if (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target }
}
if ((Test-Path -LiteralPath $dest) -and !(Get-ChildItem -LiteralPath $dest -Force)) {
    [IO.Directory]::Delete($dest)
}
