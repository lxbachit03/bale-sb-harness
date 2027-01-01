$ErrorActionPreference = 'Stop'
$requirements = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'requirements.json') -Raw | ConvertFrom-Json
function Find-BalePython {
    foreach ($name in @('python.exe', 'py.exe')) {
        $cmd = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if (!$cmd) { continue }
        $prefix = @()
        if ($name -eq 'py.exe') { $prefix = @('-3') }
        try {
            $version = & $cmd.Source @prefix -I -c 'import platform; print(platform.python_version())' 2>$null
        } catch { continue }
        if ($LASTEXITCODE -eq 0 -and $version -and [version]$version -ge [version]$requirements.required.python.minimum) {
            return @{ exe = $cmd.Source; prefix = $prefix }
        }
    }
}
function Invoke-BaleBootstrap([string]$Action, [hashtable]$Options) {
    $runtime = Find-BalePython
    if (!$runtime) { throw 'Python 3.10+ required. Run setup.ps1 -InstallPrerequisites and reopen PowerShell.' }
    $argv = @($runtime.prefix) + @('-I', '-B', (Join-Path $PSScriptRoot 'machine.py'), $Action)
    foreach ($key in $Options.Keys) {
        if ($key -notin @('WhatIf', 'Full', 'CheckPPH', 'Archive', 'IncludeN8n', 'N8nStopped', 'ProtectedStorage', 'InstallVisualExplainer')) { continue }
        if ($Options[$key] -is [switch]) {
            if ($Options[$key]) { $argv += "--$key" }
        } else {
            $argv += @("--$key", [string]$Options[$key])
        }
    }
    & $runtime.exe @argv
    if ($LASTEXITCODE -ne 0) { throw "BaleSBH $Action failed (exit $LASTEXITCODE). See diagnostics above." }
}
