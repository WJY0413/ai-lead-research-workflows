$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$tmp = Join-Path $env:TEMP ("ai-lead-research-smoke-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
try {
    $xlsx = Join-Path $tmp "partners.xlsx"
    python (Join-Path $root "scripts\build_partner_workbook.py") (Join-Path $root "examples\sample_partner_rows.json") $xlsx
    python (Join-Path $root "scripts\qa_background_report.py") (Join-Path $root "examples\sample_background_report.md")
    if (-not (Test-Path -LiteralPath $xlsx)) { throw "partner workbook was not created" }
    Write-Host "smoke_ok workbook=$xlsx"
} finally {
    if ($tmp -and (Test-Path -LiteralPath $tmp) -and $tmp.StartsWith([System.IO.Path]::GetTempPath(), [System.StringComparison]::OrdinalIgnoreCase)) {
        Remove-Item -LiteralPath $tmp -Recurse -Force
    }
}
