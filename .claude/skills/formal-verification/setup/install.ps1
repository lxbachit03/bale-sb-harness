# Tải Z3, cvc5, TLC và Lean về ~/.formal-tools rồi đặt biến môi trường của User. Cách dùng: xem README.md.
param(
    [ValidateSet('z3', 'cvc5', 'tla', 'lean')][string[]]$Tools = @('z3', 'cvc5', 'tla'),
    [string]$Target = "$HOME\.formal-tools",
    [switch]$NoEnv
)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$catalog = @{
    z3   = @{ Url = 'https://github.com/Z3Prover/z3/releases/download/z3-5.1.0/z3_solver-5.1.0.0-py3-none-win_amd64.whl'
              Hash = '1561efd36e06f4cb7cbf11b63a2fba8fc8fdeb9c5754df90c84f9bd7a4864552'; Exe = 'z3.exe'; Env = 'Z3_EXE' }
    cvc5 = @{ Url = 'https://github.com/cvc5/cvc5/releases/download/cvc5-1.3.4/cvc5-Win64-x86_64-shared.zip'
              Hash = 'acacd00709c37b0e7a9ce15e0dbbe08accfc7ed5b829c5e4709a56230f9fe18c'; Exe = 'cvc5.exe'; Env = 'CVC5_EXE' }
    tla  = @{ Url = 'https://github.com/tlaplus/tlaplus/releases/download/v1.7.4/tla2tools.jar'
              Hash = '936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88'; Exe = 'tla2tools.jar'; Env = 'TLA2TOOLS_JAR' }
    lean = @{ Url = 'https://github.com/leanprover/lean4/releases/download/v4.36.0/lean-4.36.0-windows.tar.zst'
              Hash = '8b910f5395fe13b70f2f662831e3fdbd523686e4ec999919927b1c18b505b696'; Exe = 'lean.exe'; Env = 'LEAN_EXE' }
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
foreach ($tool in $Tools) {
    $c = $catalog[$tool]
    $dir = Join-Path $Target $tool
    New-Item -ItemType Directory -Force $dir | Out-Null
    $file = Join-Path $dir ($c.Url -split '/')[-1]
    if (-not (Test-Path $file)) { Write-Host "Đang tải $tool..."; Invoke-WebRequest $c.Url -OutFile $file -UseBasicParsing }
    if ((Get-FileHash $file -Algorithm SHA256).Hash -ne $c.Hash) { throw "Sai mã SHA-256: $file" }
    $out = Join-Path $dir 'files'
    if ($file -match '\.(whl|zip)$' -and -not (Test-Path $out)) { [IO.Compression.ZipFile]::ExtractToDirectory($file, $out) }
    if ($file -match '\.tar\.zst$' -and -not (Test-Path $out)) {
        New-Item -ItemType Directory $out | Out-Null
        & "$env:SystemRoot\System32\tar.exe" -xf $file -C $out
        if ($LASTEXITCODE -ne 0) { Remove-Item -LiteralPath $out -Recurse -Force; throw 'tar của Windows không giải nén được .zst. Dùng 7-Zip bản mới để giải nén vào thư mục files.' }
    }
    $exe = Get-ChildItem $dir -Recurse -Filter $c.Exe | Select-Object -First 1 -ExpandProperty FullName
    if (-not $exe) { throw "Không thấy $($c.Exe) trong $dir" }
    if (-not $NoEnv) { [Environment]::SetEnvironmentVariable($c.Env, $exe, 'User') }
    Write-Host "$tool : $($c.Env) = $exe"
}
Write-Host 'Xong. Mở lại cửa sổ dòng lệnh và Claude Code để nhận biến môi trường.'
