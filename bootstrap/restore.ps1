[CmdletBinding()]
param([Parameter(Mandatory)][string]$Archive, [switch]$IncludeN8n, [switch]$N8nStopped, [switch]$ProtectedStorage, [switch]$WhatIf)
. (Join-Path $PSScriptRoot 'common.ps1')
Invoke-BaleBootstrap 'restore' $PSBoundParameters
