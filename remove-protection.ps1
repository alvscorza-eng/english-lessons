# Script para REMOVER proteção de autenticação de todos os arquivos HTML

$rootPath = "C:\Users\User\Desktop\English Study\EnglishHub"

$filesProcessed = 0
$filesSkipped = 0

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Removing Authentication Protection" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Remove proteção do arquivo principal
Write-Host "Processing main file..." -ForegroundColor Yellow

$mainFile = "$rootPath\englishgrammar.html"
if (Test-Path $mainFile) {
    $content = Get-Content $mainFile -Raw -Encoding UTF8
    
    if ($content -match "auth-guard\.js") {
        # Remove as linhas de proteção
        $content = $content -replace '\s*<!-- .* PROTECTED.*-->\s*\n', ''
        $content = $content -replace '\s*<script src=".*auth-guard\.js"></script>\s*\n', ''
        
        Set-Content -Path $mainFile -Value $content -Encoding UTF8
        Write-Host "  Main page - Protection removed" -ForegroundColor Green
        $filesProcessed++
    } else {
        Write-Host "  Main page - No protection found" -ForegroundColor Gray
        $filesSkipped++
    }
}

# Remove proteção dos arquivos de lições
Write-Host "`nProcessing Lessons folder..." -ForegroundColor Yellow

$lessonFiles = Get-ChildItem -Path "$rootPath\Lessons" -Filter "lesson*.html" -ErrorAction SilentlyContinue

foreach ($file in $lessonFiles) {
    if ($file.Length -eq 0) {
        Write-Host "  $($file.Name) - EMPTY FILE (skipped)" -ForegroundColor Red
        $filesSkipped++
        continue
    }
    
    $content = Get-Content $file.FullName -Raw -Encoding UTF8
    
    if ($content -match "auth-guard\.js") {
        # Remove as linhas de proteção
        $content = $content -replace '\s*<!-- .* PROTECTED.*-->\s*\n', ''
        $content = $content -replace '\s*<script src=".*auth-guard\.js"></script>\s*\n', ''
        
        Set-Content -Path $file.FullName -Value $content -Encoding UTF8
        Write-Host "  $($file.Name) - Protection removed" -ForegroundColor Green
        $filesProcessed++
    } else {
        Write-Host "  $($file.Name) - No protection found" -ForegroundColor Gray
        $filesSkipped++
    }
}

# Remove proteção dos arquivos de atividades
Write-Host "`nProcessing Activities folders..." -ForegroundColor Yellow

$activityFolders = Get-ChildItem -Path "$rootPath\Lessons\activities" -Directory -ErrorAction SilentlyContinue

foreach ($folder in $activityFolders) {
    $htmlFiles = Get-ChildItem -Path $folder.FullName -Filter "*.html" -Recurse -ErrorAction SilentlyContinue
    
    if ($htmlFiles.Count -gt 0) {
        Write-Host "  $($folder.Name)..." -ForegroundColor Cyan
    }
    
    foreach ($file in $htmlFiles) {
        if ($file.Length -eq 0) {
            Write-Host "    $($file.Name) - EMPTY FILE (skipped)" -ForegroundColor Red
            $filesSkipped++
            continue
        }
        
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        
        if ($content -match "auth-guard\.js") {
            # Remove as linhas de proteção
            $content = $content -replace '\s*<!-- .* PROTECTED.*-->\s*\n', ''
            $content = $content -replace '\s*<script src=".*auth-guard\.js"></script>\s*\n', ''
            
            Set-Content -Path $file.FullName -Value $content -Encoding UTF8
            Write-Host "    $($file.Name) - Protection removed" -ForegroundColor Green
            $filesProcessed++
        } else {
            # Write-Host "    $($file.Name) - No protection found" -ForegroundColor Gray
            $filesSkipped++
        }
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Files processed: $filesProcessed" -ForegroundColor Green
Write-Host "Files skipped: $filesSkipped" -ForegroundColor Gray
Write-Host ""
Write-Host "Protection removed from all pages!" -ForegroundColor Green
Write-Host ""

Read-Host "Press ENTER to exit"
