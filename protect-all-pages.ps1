# Script para adicionar proteção de autenticação em todos os arquivos HTML
# Executa este script para proteger todas as páginas automaticamente

$rootPath = "C:\Users\User\Desktop\English Study\EnglishHub"

# Define os diretórios a proteger
$directories = @(
    "$rootPath\Lessons",
    "$rootPath\Lessons\activities"
)

$protectionScript = @"
    <!-- PROTECTED: Login required -->
    <script src="../../auth/auth-guard.js"></script>

"@

$protectionScriptLessons = @"
    <!-- PROTECTED: Login required -->
    <script src="../auth/auth-guard.js"></script>

"@

$filesProtected = 0
$filesSkipped = 0

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Protecting HTML Files" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Protege arquivos na pasta Lessons (lesson1.html até lesson12.html)
Write-Host "Processing Lessons folder..." -ForegroundColor Yellow

$lessonFiles = Get-ChildItem -Path "$rootPath\Lessons" -Filter "lesson*.html"

foreach ($file in $lessonFiles) {
    $content = Get-Content $file.FullName -Raw -Encoding UTF8
    
    # Verifica se já tem proteção
    if ($content -match "auth-guard\.js") {
        Write-Host "  $($file.Name) - Already protected" -ForegroundColor Gray
        $filesSkipped++
        continue
    }
    
    # Adiciona proteção após o <title>
    $newContent = $content -replace '(<title>.*?</title>)', '$1' + "`n$protectionScriptLessons"
    
    Set-Content -Path $file.FullName -Value $newContent -Encoding UTF8 -NoNewline
    Write-Host "  $($file.Name) - Protected" -ForegroundColor Green
    $filesProtected++
}

# Protege arquivos nas pastas de atividades
Write-Host "`nProcessing Activities folders..." -ForegroundColor Yellow

$activityFolders = Get-ChildItem -Path "$rootPath\Lessons\activities" -Directory

foreach ($folder in $activityFolders) {
    Write-Host "  $($folder.Name)..." -ForegroundColor Cyan
    
    $htmlFiles = Get-ChildItem -Path $folder.FullName -Filter "*.html" -Recurse
    
    foreach ($file in $htmlFiles) {
        $content = Get-Content $file.FullName -Raw -Encoding UTF8
        
        # Verifica se já tem proteção
        if ($content -match "auth-guard\.js") {
            Write-Host "    $($file.Name) - Already protected" -ForegroundColor Gray
            $filesSkipped++
            continue
        }
        
        # Adiciona proteção após o <title>
        $newContent = $content -replace '(<title>.*?</title>)', '$1' + "`n$protectionScript"
        
        Set-Content -Path $file.FullName -Value $newContent -Encoding UTF8 -NoNewline
        Write-Host "    $($file.Name) - Protected" -ForegroundColor Green
        $filesProtected++
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Files protected: $filesProtected" -ForegroundColor Green
Write-Host "Files skipped: $filesSkipped" -ForegroundColor Gray
Write-Host ""
Write-Host "All pages now require login!" -ForegroundColor Green
Write-Host ""

Read-Host "Press ENTER to exit"
