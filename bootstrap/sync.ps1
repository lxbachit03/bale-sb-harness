[CmdletBinding()]
param([switch]$WhatIf)
. (Join-Path $PSScriptRoot 'common.ps1')
Invoke-BaleBootstrap 'sync' $PSBoundParameters
