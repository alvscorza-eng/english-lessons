$lessonsPath = 'c:\Users\User\Desktop\English Study\EnglishHub\Lessons'
$templateLesson = Join-Path $lessonsPath 'lesson3.html'
$templateActivity = Join-Path $lessonsPath 'activities\lesson2'

$plans = @{
  7 = @{
    subtitle = 'Consolidacao B1+: foco em present perfect, comparacoes e condicionais.'
    grammar = @(
      'Present perfect vs simple past: experiencias e tempo definido',
      'Present perfect com for/since/already/yet/just',
      'Comparatives and superlatives em contexto real',
      'Quantifiers: much, many, few, little, enough e too',
      'Zero e first conditional para regras e previsoes',
      'Relative clauses: who, which, that, where'
    )
    vocab = @(
      'Work and careers: cargos, rotina e objetivos profissionais',
      'Technology and internet: ferramentas, apps e seguranca digital',
      'Health and lifestyle: sintomas, habitos e bem-estar',
      'Environment and sustainability: clima, consumo e impacto',
      'Education and study skills: aprendizagem, foco e planejamento',
      'News and current events: manchetes, opinioes e fatos'
    )
  }
  8 = @{
    subtitle = 'Transicao B1+ para B2: hipotese, deducao e comunicacao mais precisa.'
    grammar = @(
      'Second conditional: hipotese no presente/futuro',
      'Modal verbs of deduction: must, might, cant',
      'Passive voice no presente e no passado',
      'Reported speech: afirmacoes e mudanca de tempo verbal',
      'Gerunds vs infinitives apos verbos e expressoes',
      'Phrasal verbs: separaveis e inseparaveis'
    )
    vocab = @(
      'Travel problems and solutions: aeroportos, reservas e imprevistos',
      'Business meetings and negotiations: reunioes e acordos',
      'Crime and law: seguranca, regras e justica',
      'Media and social networks: conteudo, alcance e engajamento',
      'Nuanced feelings and reactions em conversacao',
      'High-frequency collocations para fluencia natural'
    )
  }
  9 = @{
    subtitle = 'B2 em desenvolvimento: narrativa, naturalidade e estrategias de discurso.'
    grammar = @(
      'Past perfect e narrative tenses para contar historias',
      'Used to, would e be used to: habitos e adaptacao',
      'Relative clauses defining e non-defining',
      'Question tags e enfase em conversas',
      'Indirect questions e formulacoes polidas',
      'Causative: have/get something done'
    )
    vocab = @(
      'Storytelling and sequencing language',
      'Housing and urban life: cidade, servicos e moradia',
      'Science and innovation: pesquisa e tecnologia',
      'Finance and money management no dia a dia',
      'Culture, arts and entertainment com opiniao critica',
      'Idioms essenciais para conversacao B2'
    )
  }
  10 = @{
    subtitle = 'B2 consolidado: argumentacao, hipotese passada e linguagem formal.'
    grammar = @(
      'Third conditional: hipotese irreal no passado',
      'Wish / If only com passado e past perfect',
      'Past modals: should have, could have, might have',
      'Advanced passives e estruturas impessoais',
      'Reported questions e reported commands',
      'Discourse markers para coesao oral e escrita'
    )
    vocab = @(
      'Global issues and geopolitics vocabulary',
      'Academic vocabulary base para leitura e debate',
      'Leadership and performance no trabalho',
      'Customer service and persuasion language',
      'Formal emails, meetings and presentations',
      'Debate and argumentation: concordar, discordar e justificar'
    )
  }
  11 = @{
    subtitle = 'Entrada no C1: controle de estilo, enfase e sofisticacao gramatical.'
    grammar = @(
      'Mixed conditionals em cenarios complexos',
      'Inversion for emphasis: never have I, rarely do we',
      'Cleft sentences: it is/what para foco informacional',
      'Advanced relative clauses com preposicoes',
      'Hedging language para opiniao cuidadosa',
      'Nominalization para escrita mais academica'
    )
    vocab = @(
      'Abstract nouns and conceptual language',
      'Advanced collocations para precisao lexical',
      'Metaphors and figurative expressions',
      'Policy and society: cidadania, direitos e deveres',
      'Research and data language para analise',
      'Essay connectors e organizacao argumentativa'
    )
  }
  12 = @{
    subtitle = 'C1 basico: comunicacao avancada integrada para estudo e trabalho.'
    grammar = @(
      'Complex sentence variety e subordinacao avancada',
      'Subjunctive e recomendacoes formais',
      'Advanced linking and cohesion strategies',
      'Register shift: formal vs informal com controle',
      'Error correction and proofreading strategies',
      'Final integrated review: B2 avancado para C1 basico'
    )
    vocab = @(
      'C1 conversation chunks para fluidez natural',
      'Academic discussions: concordancia e contra-argumento',
      'Professional communication em ambientes globais',
      'Problem-solving and negotiation language',
      'Cross-cultural communication and pragmatics',
      'Final lexical revision and fluency boosters'
    )
  }
}

function New-LessonList([string[]]$items, [string]$lessonFolder, [string]$prefix) {
  $html = ''
  for ($i = 0; $i -lt $items.Count; $i++) {
    $n = $i + 1
    $itemClass = if ($prefix -eq 'grammar') { 'grammar-item' } else { 'vocab-item' }
    $html += "                <li class=`"lesson-item $itemClass`">`r`n"
    $html += "                    <a href=`"activities/$lessonFolder/$prefix$n.html`" class=`"lesson-link`">`r`n"
    $html += "                        <span>$n. $($items[$i])</span>`r`n"
    $html += "                        <i class=`"fas fa-chevron-right`"></i>`r`n"
    $html += "                    </a>`r`n"
    $html += "                </li>`r`n"
  }
  return $html
}

for ($lesson = 7; $lesson -le 12; $lesson++) {
  $plan = $plans[$lesson]
  $lessonFile = Join-Path $lessonsPath "lesson$lesson.html"

  $content = Get-Content -Raw $templateLesson
  $content = $content.Replace('Ingles 3 - Gramatica e Vocabulario', "Ingles $lesson - Gramatica e Vocabulario")
  $content = $content.Replace('<h1>Ingles 3</h1>', "<h1>Ingles $lesson</h1>")
  $content = $content.Replace('Intermediario inicial (B1): ampliacao de fluencia com estruturas uteis e vocabulario frequente.', $plan.subtitle)
  $content = $content.Replace('activities/lesson3/', "activities/lesson$lesson/")
  $content = $content.Replace('cloze3.html', "cloze$lesson.html")
  $content = $content.Replace('match3.html', "match$lesson.html")
  $content = $content.Replace('quiz3.html', "quiz$lesson.html")
  $content = $content.Replace('dictation3.html', "dictation$lesson.html")
  $content = $content.Replace('<div><strong>Ingles 3</strong></div>', "<div><strong>Ingles $lesson</strong></div>")

  $grammarList = New-LessonList -items $plan.grammar -lessonFolder "lesson$lesson" -prefix 'grammar'
  $vocabList = New-LessonList -items $plan.vocab -lessonFolder "lesson$lesson" -prefix 'vocab'

  $grammarPattern = '(?s)(<h2 class="section-title grammar-title">.*?</h2>\s*<ul class="lesson-list">)(.*?)(\s*</ul>)'
  $vocabPattern = '(?s)(<h2 class="section-title vocab-title">.*?</h2>\s*<ul class="lesson-list">)(.*?)(\s*</ul>)'

  $content = [regex]::Replace($content, $grammarPattern, ('$1`r`n' + $grammarList + '            $3'), 1)
  $content = [regex]::Replace($content, $vocabPattern, ('$1`r`n' + $vocabList + '            $3'), 1)

  Set-Content -Path $lessonFile -Value $content -Encoding UTF8

  $activityDest = Join-Path $lessonsPath "activities\lesson$lesson"
  if (Test-Path $activityDest) { Remove-Item -Recurse -Force $activityDest }
  Copy-Item -Recurse -Force $templateActivity $activityDest

  $renames = @{
    'cloze2.html' = "cloze$lesson.html"
    'match2.html' = "match$lesson.html"
    'quiz2.html' = "quiz$lesson.html"
    'dictation2.html' = "dictation$lesson.html"
  }
  foreach ($old in $renames.Keys) {
    $oldPath = Join-Path $activityDest $old
    if (Test-Path $oldPath) { Rename-Item -Path $oldPath -NewName $renames[$old] -Force }
  }

  Get-ChildItem -Path $activityDest -Filter '*.html' -File | ForEach-Object {
    $html = Get-Content -Raw $_.FullName
    $html = $html.Replace('../../lesson2.html', "../../lesson$lesson.html")
    $html = $html.Replace('../lesson2.html', "../lesson$lesson.html")
    $html = $html.Replace('Lesson 2', "Lesson $lesson")
    $html = $html.Replace('lesson 2', "lesson $lesson")
    $html = $html.Replace('lesson2', "lesson$lesson")
    $html = $html.Replace('Ingles 2', "Ingles $lesson")
    $html = $html.Replace('Inglês 2', "Ingles $lesson")
    $html = $html.Replace('cloze2.html', "cloze$lesson.html")
    $html = $html.Replace('match2.html', "match$lesson.html")
    $html = $html.Replace('quiz2.html', "quiz$lesson.html")
    $html = $html.Replace('dictation2.html', "dictation$lesson.html")
    Set-Content -Path $_.FullName -Value $html -Encoding UTF8
  }

  for ($i = 1; $i -le 6; $i++) {
    $gPath = Join-Path $activityDest "grammar$i.html"
    if (Test-Path $gPath) {
      $g = Get-Content -Raw $gPath
      $topic = $plan.grammar[$i - 1]
      $g = [regex]::Replace($g, '(?s)<title>.*?</title>', "<title>Grammar $i - Lesson $lesson</title>", 1)
      $g = [regex]::Replace($g, '(?s)<h1>.*?</h1>', "<h1>Grammar $i</h1>", 1)
      $g = [regex]::Replace($g, '(?s)<p class="subtitle">.*?</p>', "<p class=`"subtitle`">$topic</p>", 1)
      Set-Content -Path $gPath -Value $g -Encoding UTF8
    }

    $vPath = Join-Path $activityDest "vocab$i.html"
    if (Test-Path $vPath) {
      $v = Get-Content -Raw $vPath
      $vtopic = $plan.vocab[$i - 1]
      $v = [regex]::Replace($v, '(?s)<title>.*?</title>', "<title>Ingles $lesson - Vocabulario $i</title>", 1)
      $v = [regex]::Replace($v, '(?s)<h1>.*?</h1>', "<h1>Vocabulario $i</h1>", 1)
      $v = [regex]::Replace($v, '(?s)<p class="subtitle">.*?</p>', "<p class=`"subtitle`">$vtopic</p>", 1)
      Set-Content -Path $vPath -Value $v -Encoding UTF8
    }
  }
}

$audioPath = Join-Path $lessonsPath 'audio'
$audioTemplate = Join-Path $audioPath 'lesson2'
for ($lesson = 7; $lesson -le 12; $lesson++) {
  $dest = Join-Path $audioPath "lesson$lesson"
  if (Test-Path $audioTemplate) {
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force $audioTemplate $dest
  } elseif (-not (Test-Path $dest)) {
    New-Item -ItemType Directory -Path $dest | Out-Null
  }
}

Write-Output 'Lessons 7-12 geradas com sucesso.'