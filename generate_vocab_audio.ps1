Add-Type -AssemblyName System.Speech

$baseDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$vocabDir = Join-Path $baseDir "Lessons\activities\lesson1"
$audioDir = Join-Path $baseDir "Lessons\audio\lesson1"
$tempDir = Join-Path $baseDir "Lessons\audio\lesson1\_temp_wav"

New-Item -ItemType Directory -Path $audioDir -Force | Out-Null
New-Item -ItemType Directory -Path $tempDir -Force | Out-Null

$vocabFiles = Get-ChildItem -Path $vocabDir -Filter "vocab*.html" | Sort-Object Name
if (-not $vocabFiles) {
    Write-Host "Nenhum arquivo vocab*.html encontrado."
    exit 1
}

$regex = [regex]::new('<article class="vocab-card"><h3>(?<text>.*?)</h3><p>.*?</p>(?:<div class="image-placeholder">.*?</div>|<img class="vocab-image"[^>]*>)<audio controls><source src="../../audio/lesson1/(?<file>[^"]+)"', [System.Text.RegularExpressions.RegexOptions]::Singleline)
$pairs = [ordered]@{}

foreach ($file in $vocabFiles) {
    $content = Get-Content -Raw -Encoding UTF8 $file.FullName
    $matches = $regex.Matches($content)

    foreach ($match in $matches) {
        $text = $match.Groups['text'].Value
        $audioName = $match.Groups['file'].Value.Trim()

        $text = [System.Net.WebUtility]::HtmlDecode($text)
        $text = [regex]::Replace($text, '<.*?>', '')
        $text = [regex]::Replace($text, '[^\p{L}\p{N}\p{P}\p{Zs}]', '')
        $text = [regex]::Replace($text, '\s+', ' ').Trim()

        if (-not [string]::IsNullOrWhiteSpace($text) -and -not [string]::IsNullOrWhiteSpace($audioName)) {
            if (-not $pairs.Contains($audioName)) {
                $pairs[$audioName] = $text
            }
        }
    }
}

if ($pairs.Count -eq 0) {
    Write-Host "Nenhum item de vocabulário para gerar áudio."
    exit 1
}

$ffmpegPath = (Get-Command ffmpeg -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source)
if (-not $ffmpegPath) {
    $wingetFfmpeg = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
    if ($wingetFfmpeg) {
        $ffmpegPath = $wingetFfmpeg
    }
}
if (-not $ffmpegPath) {
    Write-Host "ffmpeg não encontrado no PATH nem na pasta do WinGet."
    exit 1
}

$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voiceName = "Microsoft Zira Desktop"
$availableVoices = $synth.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name }
if ($availableVoices -contains $voiceName) {
    $synth.SelectVoice($voiceName)
}
$synth.Rate = 0

$total = $pairs.Count
$index = 0

foreach ($entry in $pairs.GetEnumerator() | Sort-Object Name) {
    $index++
    $audioName = $entry.Key
    $text = $entry.Value

    $wavPath = Join-Path $tempDir ([System.IO.Path]::ChangeExtension($audioName, "wav"))
    $mp3Path = Join-Path $audioDir $audioName

    $synth.SetOutputToWaveFile($wavPath)
    $synth.Speak($text)
    $synth.SetOutputToNull()

    & $ffmpegPath -y -loglevel error -i $wavPath -filter:a "atempo=0.6" -codec:a libmp3lame -q:a 4 $mp3Path

    if ($LASTEXITCODE -ne 0) {
        Write-Host "[$index/$total] ERRO -> $audioName"
    }
    else {
        Write-Host "[$index/$total] OK -> $audioName | $text"
    }
}

$synth.Dispose()
Remove-Item -Path $tempDir -Recurse -Force

Write-Host "Concluído: $total áudios MP3 gerados em $audioDir com velocidade 0.6x."
