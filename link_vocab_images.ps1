$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$base = Join-Path $root "Lessons\activities\lesson1"
$files = Get-ChildItem -Path $base -Filter "vocab*.html"

foreach ($file in $files) {
    $content = Get-Content -Raw -Encoding UTF8 $file.FullName

    $content = [regex]::Replace(
        $content,
        '(?s)\.image-placeholder\s*\{.*?\}',
@'
        .vocab-image {
            width: 100%;
            height: 120px;
            border: 2px solid #f0f0f0;
            border-radius: 10px;
            object-fit: cover;
            background: #fff8f8;
            margin-bottom: 10px;
        }
'@
    )

    $pattern = '<article class="vocab-card"><h3>(?<h3>.*?)</h3><p>(?<p>.*?)</p><div class="image-placeholder">.*?</div><audio controls><source src="\.\./\.\./audio/lesson1/(?<audio>[^"]+)" type="audio/mpeg"></audio></article>'

    $content = [regex]::Replace(
        $content,
        $pattern,
        {
            param($m)
            $h3 = $m.Groups['h3'].Value
            $p = $m.Groups['p'].Value
            $audio = $m.Groups['audio'].Value
            $name = [System.IO.Path]::GetFileNameWithoutExtension($audio)
            return ('<article class="vocab-card"><h3>{0}</h3><p>{1}</p><img class="vocab-image" src="images/{2}.png" alt="{0}"><audio controls><source src="../../audio/lesson1/{3}" type="audio/mpeg"></audio></article>' -f $h3, $p, $name, $audio)
        },
        [System.Text.RegularExpressions.RegexOptions]::Singleline
    )

    Set-Content -Path $file.FullName -Value $content -Encoding UTF8
    Write-Host "Atualizado: $($file.Name)"
}
