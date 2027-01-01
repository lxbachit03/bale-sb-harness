[CmdletBinding()]
param([switch]$InstallPrerequisites, [switch]$InstallVisualExplainer, [switch]$WhatIf)
. (Join-Path $PSScriptRoot 'common.ps1')
if ($InstallPrerequisites) {
    $missing = @()
    if (!(Get-Command git.exe -ErrorAction SilentlyContinue)) { $missing += $requirements.required.git.winget }
    if (!(Find-BalePython)) { $missing += $requirements.required.python.winget }
    if ($InstallVisualExplainer -and !(Get-Command npm.cmd -ErrorAction SilentlyContinue)) { $missing += 'OpenJS.NodeJS.LTS' }
    foreach ($id in $missing) {
        Write-Host "Install via winget: $id"
        if (!$WhatIf) {
            & winget.exe install --exact --id $id --source winget
            if ($LASTEXITCODE -ne 0) { throw "Install failed: $id" }
        }
    }
    if ($missing.Count) {
        Write-Host 'After installation, reopen PowerShell and run setup again.'
        return
    }
}
$null = $PSBoundParameters.Remove('InstallPrerequisites')
Invoke-BaleBootstrap 'setup' $PSBoundParameters
