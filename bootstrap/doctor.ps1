[CmdletBinding()]
param([switch]$Full, [switch]$CheckPPH)
. (Join-Path $PSScriptRoot 'common.ps1')
Invoke-BaleBootstrap 'doctor' $PSBoundParameters
