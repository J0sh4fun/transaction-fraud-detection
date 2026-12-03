param(
    [switch]$Offline,
    [switch]$Final
)

$ErrorActionPreference = 'Stop'
$buildDir = Join-Path $PSScriptRoot 'build'
$cover = Join-Path $PSScriptRoot 'cover/cover.pdf'
if (-not (Test-Path -LiteralPath $cover -PathType Leaf)) {
    throw 'Export report/cover/cover.docx to report/cover/cover.pdf before building.'
}

Push-Location -LiteralPath $PSScriptRoot
try {
    python generate_assets.py
    if ($LASTEXITCODE -ne 0) { throw 'Failed to generate the report assets.' }

    $mode = if ($Final) { '\def\ReportFinal{}' } else { '\def\ReportDraft{}' }
    $options = @('--keep-logs', '--outdir', $buildDir)
    if ($Offline) { $options += '--only-cached' }
    ($mode, '\input{main.tex}') | tectonic @options -- -
    if ($LASTEXITCODE -ne 0) { throw 'LaTeX compilation failed.' }

    $log = Join-Path $buildDir 'texput.log'
    $warnings = 'undefined (references|citations)|(?:Reference|Citation) .* undefined|Rerun to get cross-references right'
    if (Select-String -LiteralPath $log -Pattern $warnings -Quiet) {
        throw 'LaTeX compilation left unresolved references. See report/build/texput.log.'
    }
    $sourcePdf = Join-Path $buildDir 'texput.pdf'
    $outputPdf = Join-Path $buildDir 'bao-cao.pdf'
    Move-Item -LiteralPath $sourcePdf -Destination $outputPdf -Force
    Write-Output $outputPdf
} finally {
    Pop-Location
}
