# Cài Blender MCP 1.0.3 (bản chính thức của Blender Lab) vào ~/.blender-mcp/v1.0.3. Cách dùng: xem README.md.
param([string]$Target = "$HOME\.blender-mcp\v1.0.3")
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$base = 'https://projects.blender.org/lab/blender_mcp/releases/download/v1.0.3'
$files = [ordered]@{
    'mcp-1.0.3.zip'      = 'a7a9da816192502e5a0a202a396444e266b47d8fc4f74ad4698048bd43040707'
    'blender-1.0.3.mcpb' = 'd6fe04dd17767f7c7fb452142f1f0e6787db575db49f3976a166142683b5b97e'
}
$blender = $env:BLENDER_PATH
if (-not $blender) {
    $blender = Get-ChildItem 'C:\Program Files\Blender Foundation\Blender *\blender.exe' -ErrorAction SilentlyContinue |
        Sort-Object { [version]($_.Directory.Name -replace '^Blender ', '') } | Select-Object -Last 1 -ExpandProperty FullName
}
if (-not $blender) { throw 'Không thấy Blender. Cài Blender, hoặc đặt BLENDER_PATH tới blender.exe.' }
if (Test-Path "$Target\venv") { throw "Đã cài ở $Target. Muốn cài lại thì đổi tên thư mục đó trước." }

New-Item -ItemType Directory -Force $Target | Out-Null
foreach ($name in $files.Keys) {
    $path = Join-Path $Target $name
    if (-not (Test-Path $path)) { Invoke-WebRequest "$base/$name" -OutFile $path -UseBasicParsing }
    if ((Get-FileHash $path -Algorithm SHA256).Hash -ne $files[$name]) { throw "Sai mã SHA-256: $path" }
}
function Invoke-Step([string]$Exe, [string[]]$Arguments) {
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Lỗi khi chạy: $Exe $Arguments" }
}
$server = "$Target\server"
Add-Type -AssemblyName System.IO.Compression.FileSystem
if (-not (Test-Path $server)) { [IO.Compression.ZipFile]::ExtractToDirectory("$Target\blender-1.0.3.mcpb", $server) }
Invoke-Step 'python' @('-I', '-m', 'venv', "$Target\venv")
$py = "$Target\venv\Scripts\python.exe"
Invoke-Step $py @('-m', 'pip', 'install', '--quiet', 'docutils', 'mcp[cli]>=1.2.0,<2', 'pyyaml', 'setuptools')
Invoke-Step $py @('-m', 'pip', 'install', '--quiet', '--no-deps', '--no-build-isolation', $server)
$old = $env:BLENDER_USER_RESOURCES
try {
    $env:BLENDER_USER_RESOURCES = "$Target\profile"
    Invoke-Step $blender @('--command', 'extension', 'install-file', '-r', 'user_default', '-e', "$Target\mcp-1.0.3.zip")
} finally { $env:BLENDER_USER_RESOURCES = $old }
if (-not (Test-Path "$Target\venv\Scripts\blender-mcp.exe")) { throw 'Thiếu blender-mcp.exe sau khi cài.' }
if (-not (Test-Path "$Target\profile\extensions\user_default\mcp")) { throw 'Thiếu add-on trong profile.' }
Write-Host 'Xong. Mở phiên Claude Code mới và chấp nhận máy chủ blender khi được hỏi.'
