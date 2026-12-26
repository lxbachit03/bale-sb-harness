# Cài Motion Studio 0.4.1 vào cả hai thư mục skill của repo này. Cách dùng: xem README.md cùng thư mục.
param([string]$Zip = "$PSScriptRoot\motion-studio-0.4.1.zip")
$ErrorActionPreference = 'Stop'
$expected = '2c697e8a4a22d960dfdcb3faec19aa40ec4c47e2ab62b93d905d4a86dec647ee'
$repo = (Resolve-Path "$PSScriptRoot\..\..\..\..").Path
if (-not (Test-Path $Zip)) { throw "Không thấy $Zip. Chép tệp zip vào thư mục này, xem README.md." }
$Zip = (Resolve-Path $Zip).Path
if ((Get-FileHash $Zip -Algorithm SHA256).Hash -ne $expected) { throw "Sai mã SHA-256. Hãy tải lại đúng bản 0.4.1: $Zip" }
$targets = "$repo\.agents\skills\motion-studio", "$repo\.claude\skills\motion-studio"
foreach ($t in $targets) { if (Test-Path "$t\SKILL.md") { throw "Đã cài ở $t. Gỡ theo README.md trước khi cài lại." } }

$tmp = Join-Path $env:TEMP ("motion-studio-" + [guid]::NewGuid())
try {
    Expand-Archive $Zip $tmp
    $skill = Get-ChildItem $tmp -Recurse -Filter SKILL.md | Where-Object { $_.Directory.Name -eq 'motion-studio' } | Select-Object -First 1
    if (-not $skill) { throw 'Không thấy motion-studio/SKILL.md trong tệp zip.' }
    # Dấu nháy kép bên trong mô tả làm hỏng phần đầu SKILL.md, nên đổi cặp nháy ngoài thành nháy đơn và nhân đôi nháy đơn bên trong.
    $utf8 = New-Object System.Text.UTF8Encoding $false
    $text = [IO.File]::ReadAllText($skill.FullName, $utf8)
    $fixed = [regex]::Replace($text, '(?m)^description: "(.*)"(\r?)$', { param($m) "description: '" + $m.Groups[1].Value.Replace("'", "''") + "'" + $m.Groups[2].Value })
    if ($fixed -eq $text) { throw 'Không tìm thấy dòng description cần sửa trong SKILL.md.' }
    [IO.File]::WriteAllText($skill.FullName, $fixed, $utf8)
    foreach ($t in $targets) {
        New-Item -ItemType Directory -Force "$t\setup" | Out-Null
        Copy-Item "$($skill.Directory.FullName)\*" $t -Recurse
        # Hai bản skill phải giống nhau, nên cả hai cùng giữ tệp zip.
        $copy = "$t\setup\motion-studio-0.4.1.zip"
        if (-not (Test-Path $copy)) { Copy-Item $Zip $copy }
    }
} finally { if (Test-Path $tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force } }

npm install --no-audit --no-fund --prefix $targets[1]
if ($LASTEXITCODE -ne 0) { throw 'npm install bị lỗi.' }
Copy-Item "$($targets[1])\package-lock.json" $targets[0]
Write-Host 'Xong. Mở phiên Claude Code mới để nạp skill.'
