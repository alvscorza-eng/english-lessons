Add-Type -AssemblyName System.Drawing

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$base = Join-Path $root "Lessons\activities\lesson1"
$imagesDir = Join-Path $base "images"
$listFile = Join-Path $imagesDir "lista-imagens-esperadas.txt"

if (-not (Test-Path $listFile)) {
    Write-Host "Lista não encontrada: $listFile"
    exit 1
}

$allLines = Get-Content -Path $listFile -Encoding UTF8
$fileNames = $allLines | Where-Object { $_ -match '\.png$' }

$imgWidth = 1200
$imgHeight = 720
$created = 0
$skipped = 0

foreach ($name in $fileNames) {
    $outPath = Join-Path $imagesDir $name

    if (Test-Path $outPath) {
        $skipped++
        continue
    }

    $bitmap = [System.Drawing.Bitmap]::new($imgWidth, $imgHeight)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)

    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit

    $graphics.Clear([System.Drawing.Color]::FromArgb(245, 248, 252))

    $borderPen = [System.Drawing.Pen]::new([System.Drawing.Color]::FromArgb(200, 210, 225), 6)
    $graphics.DrawRectangle($borderPen, 3, 3, $imgWidth - 6, $imgHeight - 6)

    $titleFont = [System.Drawing.Font]::new("Segoe UI", 50, [System.Drawing.FontStyle]::Bold)
    $nameFont = [System.Drawing.Font]::new("Segoe UI", 28, [System.Drawing.FontStyle]::Regular)
    $titleBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::FromArgb(26, 42, 108))
    $nameBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::FromArgb(70, 70, 70))

    $titleText = "Vocabulary Image"
    $label = [System.IO.Path]::GetFileNameWithoutExtension($name)

    $titleSize = $graphics.MeasureString($titleText, $titleFont)
    $nameSize = $graphics.MeasureString($label, $nameFont)

    $titleX = [float](($imgWidth - $titleSize.Width) / 2)
    $titleY = [float]220
    $nameX = [float](($imgWidth - $nameSize.Width) / 2)
    $nameY = [float]340

    $graphics.DrawString($titleText, $titleFont, $titleBrush, $titleX, $titleY)
    $graphics.DrawString($label, $nameFont, $nameBrush, $nameX, $nameY)

    $bitmap.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)

    $nameBrush.Dispose()
    $titleBrush.Dispose()
    $nameFont.Dispose()
    $titleFont.Dispose()
    $borderPen.Dispose()
    $graphics.Dispose()
    $bitmap.Dispose()

    $created++
}

Write-Host "Placeholders criados: $created"
Write-Host "Arquivos já existentes (não sobrescritos): $skipped"
Write-Host "Pasta: $imagesDir"
