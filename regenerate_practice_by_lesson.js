const fs = require('fs');
const path = require('path');

const root = __dirname;
const lessonsRoot = path.join(root, 'Lessons');

function stripTags(input) {
  return input
    .replace(/<[^>]*>/g, '')
    .replace(/&amp;/g, '&')
    .replace(/&nbsp;/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function normalizeTitle(title) {
  return title.replace(/^\d+\.\s*/, '').trim();
}

function escapeHtml(text) {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function shuffle(arr) {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function findOptions(correct, pool, count = 3) {
  const distractors = shuffle(pool.filter((item) => item !== correct)).slice(0, count - 1);
  return shuffle([correct, ...distractors]);
}

function keywordFromTopic(topic) {
  const stop = new Set([
    'the', 'and', 'for', 'with', 'from', 'that', 'this', 'have', 'has', 'had',
    'are', 'was', 'were', 'your', 'you', 'em', 'com', 'para', 'das', 'dos',
    'de', 'do', 'da', 'e', 'na', 'no', 'os', 'as', 'a', 'o', 'in', 'of', 'to'
  ]);

  const words = topic
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9\s-]/gi, ' ')
    .split(/\s+/)
    .filter(Boolean)
    .map((word) => word.replace(/^-+|-+$/g, ''))
    .filter((word) => word.length >= 3 && !stop.has(word));

  return words[0] || 'topic';
}

function parseLessonTopics(lessonNumber) {
  const lessonPath = path.join(lessonsRoot, `lesson${lessonNumber}.html`);
  const html = fs.readFileSync(lessonPath, 'utf8');

  const grammarRegex = new RegExp(`<a[^>]*href="activities/lesson${lessonNumber}/grammar\\d+\\.html"[^>]*>[\\s\\S]*?<span>([\\s\\S]*?)<\\/span>`, 'g');
  const vocabRegex = new RegExp(`<a[^>]*href="activities/lesson${lessonNumber}/vocab\\d+\\.html"[^>]*>[\\s\\S]*?<span>([\\s\\S]*?)<\\/span>`, 'g');

  const grammar = [];
  const vocab = [];

  let match;
  while ((match = grammarRegex.exec(html)) !== null) {
    grammar.push(normalizeTitle(stripTags(match[1])));
  }

  while ((match = vocabRegex.exec(html)) !== null) {
    vocab.push(normalizeTitle(stripTags(match[1])));
  }

  if (grammar.length < 6 || vocab.length < 6) {
    throw new Error(`Nao foi possivel extrair topicos completos da lesson ${lessonNumber}.`);
  }

  return { grammar, vocab };
}

function renderQuizPage({ lessonNumber, title, heading, dataArrayName, data }) {
  const backHref = `../../lesson${lessonNumber}.html`;
  const dataJson = JSON.stringify(data);

  return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(title)} - Lesson ${lessonNumber}</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d); min-height: 100vh; padding: 20px; color: #333; display: flex; align-items: center; justify-content: center; }
    .container { width: 100%; max-width: 800px; background: rgba(255,255,255,.96); border-radius: 18px; padding: 30px; position: relative; }
    .back { position: absolute; top: 14px; left: 16px; text-decoration: none; color: #1a2a6c; font-weight: 700; }
    h1 { text-align: center; margin: 10px 0 16px; color: #1a2a6c; }
    .header { display: flex; justify-content: space-between; border-bottom: 2px solid #eee; padding-bottom: 8px; margin-bottom: 14px; font-weight: 700; color: #666; }
    .question { font-size: 1.2rem; font-weight: 700; color: #1a2a6c; margin-bottom: 12px; }
    .opt { display: block; width: 100%; margin: 8px 0; padding: 11px; border: 2px solid #ddd; border-radius: 8px; cursor: pointer; background: #fff; text-align: left; }
    .opt.correct { background: #2E8B57; color: #fff; border-color: #2E8B57; }
    .opt.wrong { background: #b21f1f; color: #fff; border-color: #b21f1f; }
    .next { display: none; width: 100%; margin-top: 14px; border: none; border-radius: 8px; padding: 11px; background: #20B2AA; color: #fff; font-weight: 700; cursor: pointer; }
    .result { display: none; text-align: center; }
    .result a { display: inline-block; margin-top: 12px; text-decoration: none; color: #fff; background: #1a2a6c; padding: 10px 18px; border-radius: 8px; font-weight: 700; }
  </style>
</head>
<body>
  <div class="container">
    <a class="back" href="${backHref}">← Voltar</a>
    <h1>${escapeHtml(heading)}</h1>

    <div id="screen">
      <div class="header">
        <span id="qn">Pergunta 1 / ${data.length}</span>
        <span id="qs">Pontos: 0</span>
      </div>
      <div id="qt" class="question"></div>
      <div id="opts"></div>
      <button id="next" class="next" type="button">Próxima pergunta</button>
    </div>

    <div id="result" class="result">
      <h2>Fim do quiz</h2>
      <p>Pontuação final: <strong id="final">0</strong> de ${data.length}</p>
      <a href="${backHref}">Voltar para a lição ${lessonNumber}</a>
    </div>
  </div>

  <script>
    const ${dataArrayName} = ${dataJson};
    let idx = 0;
    let score = 0;
    let locked = false;

    const qn = document.getElementById('qn');
    const qs = document.getElementById('qs');
    const qt = document.getElementById('qt');
    const opts = document.getElementById('opts');
    const next = document.getElementById('next');

    function load() {
      locked = false;
      next.style.display = 'none';
      const row = ${dataArrayName}[idx];
      qn.textContent = 'Pergunta ' + (idx + 1) + ' / ' + ${dataArrayName}.length;
      qt.textContent = row.q;
      opts.innerHTML = '';

      row.options.forEach((option, optionIndex) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'opt';
        button.textContent = option;
        button.onclick = () => check(optionIndex, button);
        opts.appendChild(button);
      });
    }

    function check(optionIndex, button) {
      if (locked) return;
      locked = true;

      const row = ${dataArrayName}[idx];
      const buttons = opts.querySelectorAll('.opt');
      if (optionIndex === row.answer) {
        button.classList.add('correct');
        score += 1;
        qs.textContent = 'Pontos: ' + score;
      } else {
        button.classList.add('wrong');
        buttons[row.answer].classList.add('correct');
      }
      next.style.display = 'block';
    }

    next.onclick = () => {
      idx += 1;
      if (idx < ${dataArrayName}.length) {
        load();
      } else {
        document.getElementById('screen').style.display = 'none';
        document.getElementById('result').style.display = 'block';
        document.getElementById('final').textContent = score;
      }
    };

    load();
  </script>
</body>
</html>
`;
}

function renderClozePage(lessonNumber, topics) {
  const backHref = `../../lesson${lessonNumber}.html`;
  const rows = topics.map((topic, index) => ({
    pre: `${index + 1}. Palavra-chave do tópico:`,
    gap: keywordFromTopic(topic),
    post: topic
  }));

  return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fill in the Gaps - Lesson ${lessonNumber}</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d); min-height: 100vh; padding: 20px; color: #333; }
    .container { max-width: 900px; margin: 0 auto; background: rgba(255,255,255,.96); border-radius: 18px; padding: 30px; }
    .back { display: inline-block; margin-bottom: 12px; text-decoration: none; color: #1a2a6c; font-weight: 700; }
    h1 { text-align: center; margin-bottom: 8px; color: #b21f1f; }
    p { text-align: center; margin-bottom: 14px; color: #666; }
    .q { margin: 10px 0; background: #f8f9fa; border-left: 5px solid #1a2a6c; border-radius: 8px; padding: 10px; }
    input { margin: 0 8px; padding: 7px 10px; border: 2px solid #ccc; border-radius: 8px; }
    input.ok { border-color: #2E8B57; background: #e8f5e9; }
    input.bad { border-color: #b21f1f; background: #ffebee; }
    .btn { margin-top: 12px; border: none; background: #1a2a6c; color: #fff; border-radius: 8px; padding: 10px 14px; font-weight: 700; cursor: pointer; }
    .score { margin-top: 10px; font-weight: 700; color: #1a2a6c; }
  </style>
</head>
<body>
  <div class="container">
    <a class="back" href="${backHref}">← Voltar para a lição ${lessonNumber}</a>
    <h1>Fill in the Gaps</h1>
    <p>Complete com a palavra-chave de cada tópico da lição.</p>
    <div id="list"></div>
    <button id="check" type="button" class="btn">Verificar respostas</button>
    <div id="score" class="score"></div>
  </div>

  <script>
    const rows = ${JSON.stringify(rows)};
    const list = document.getElementById('list');

    rows.forEach((row, index) => {
      const wrap = document.createElement('div');
      wrap.className = 'q';
      wrap.innerHTML = '<span>' + row.pre + '</span><input id="i' + index + '" data-a="' + row.gap.toLowerCase() + '" /><span>' + row.post + '</span>';
      list.appendChild(wrap);
    });

    document.getElementById('check').onclick = () => {
      let points = 0;
      rows.forEach((_, index) => {
        const input = document.getElementById('i' + index);
        const ok = input.value.trim().toLowerCase() === input.dataset.a;
        input.classList.remove('ok', 'bad');
        input.classList.add(ok ? 'ok' : 'bad');
        if (ok) points += 1;
      });
      document.getElementById('score').textContent = 'Pontuação: ' + points + ' / ' + rows.length;
    };
  </script>
</body>
</html>
`;
}

function renderMatchPage(lessonNumber, grammar, vocab) {
  const backHref = `../../lesson${lessonNumber}.html`;
  const pairs = [
    ...grammar.map((topic, index) => ({ id: index + 1, left: `Grammar ${index + 1}`, right: topic })),
    ...vocab.map((topic, index) => ({ id: grammar.length + index + 1, left: `Vocab ${index + 1}`, right: topic }))
  ];

  return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Match the Pairs - Lesson ${lessonNumber}</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d); min-height: 100vh; padding: 20px; }
    .container { max-width: 1000px; margin: 0 auto; background: rgba(255,255,255,.96); border-radius: 18px; padding: 30px; }
    .back { display: inline-block; margin-bottom: 10px; text-decoration: none; color: #1a2a6c; font-weight: 700; }
    h1 { text-align: center; margin-bottom: 8px; color: #2E8B57; }
    p { text-align: center; margin-bottom: 12px; color: #666; }
    .score { text-align: center; margin-bottom: 10px; font-weight: 700; color: #1a2a6c; }
    .cols { display: flex; gap: 20px; }
    .col { flex: 1; }
    .btn { width: 100%; text-align: left; margin: 6px 0; border: 2px solid #ddd; border-radius: 8px; background: #fff; padding: 10px; cursor: pointer; }
    .btn.sel { background: #1a2a6c; color: #fff; border-color: #1a2a6c; }
    .btn.ok { background: #2E8B57; color: #fff; border-color: #2E8B57; }
  </style>
</head>
<body>
  <div class="container">
    <a class="back" href="${backHref}">← Voltar para a lição ${lessonNumber}</a>
    <h1>Match the Pairs</h1>
    <p>Associe cada bloco com o tópico correto da lição.</p>
    <div class="score">Pares: <span id="score">0</span> / ${pairs.length}</div>
    <div class="cols"><div class="col" id="left"></div><div class="col" id="right"></div></div>
  </div>

  <script>
    const pairs = ${JSON.stringify(pairs)};

    function shuffle(arr) {
      const copy = [...arr];
      for (let i = copy.length - 1; i > 0; i -= 1) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy;
    }

    const left = document.getElementById('left');
    const right = document.getElementById('right');
    const leftData = shuffle(pairs);
    const rightData = shuffle(pairs);

    let selectedLeft = null;
    let selectedRight = null;
    let hits = 0;

    function tryMatch() {
      if (!selectedLeft || !selectedRight) return;
      if (selectedLeft.dataset.id === selectedRight.dataset.id) {
        selectedLeft.classList.remove('sel');
        selectedRight.classList.remove('sel');
        selectedLeft.classList.add('ok');
        selectedRight.classList.add('ok');
        hits += 1;
        document.getElementById('score').textContent = String(hits);
      } else {
        const leftRef = selectedLeft;
        const rightRef = selectedRight;
        setTimeout(() => {
          leftRef.classList.remove('sel');
          rightRef.classList.remove('sel');
        }, 250);
      }
      selectedLeft = null;
      selectedRight = null;
    }

    leftData.forEach((item) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'btn';
      button.textContent = item.left;
      button.dataset.id = String(item.id);
      button.onclick = () => {
        if (button.classList.contains('ok')) return;
        if (selectedLeft) selectedLeft.classList.remove('sel');
        selectedLeft = button;
        button.classList.add('sel');
        tryMatch();
      };
      left.appendChild(button);
    });

    rightData.forEach((item) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'btn';
      button.textContent = item.right;
      button.dataset.id = String(item.id);
      button.onclick = () => {
        if (button.classList.contains('ok')) return;
        if (selectedRight) selectedRight.classList.remove('sel');
        selectedRight = button;
        button.classList.add('sel');
        tryMatch();
      };
      right.appendChild(button);
    });
  </script>
</body>
</html>
`;
}

function renderDictationPage(lessonNumber, topics) {
  const backHref = `../../lesson${lessonNumber}.html`;

  return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Audio Dictation - Lesson ${lessonNumber}</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d); min-height: 100vh; padding: 20px; }
    .container { max-width: 980px; margin: 0 auto; background: rgba(255,255,255,.96); border-radius: 18px; padding: 30px; }
    .back { display: inline-block; margin-bottom: 10px; text-decoration: none; color: #1a2a6c; font-weight: 700; }
    h1 { text-align: center; margin-bottom: 8px; color: #1a2a6c; }
    p { text-align: center; margin-bottom: 12px; color: #666; }
    .row { display: grid; grid-template-columns: 40px 120px 1fr; gap: 10px; align-items: center; background: #f8f9fa; border-left: 4px solid #20B2AA; border-radius: 8px; padding: 10px; margin: 8px 0; }
    .play { border: none; border-radius: 8px; background: #1a2a6c; color: #fff; padding: 8px; cursor: pointer; }
    .inp { border: 2px solid #ccc; border-radius: 8px; padding: 8px; }
    .inp.ok { border-color: #2E8B57; background: #e8f5e9; }
    .inp.bad { border-color: #b21f1f; background: #ffebee; }
    .btn { margin-top: 10px; border: none; border-radius: 8px; background: #20B2AA; color: #fff; padding: 10px 14px; font-weight: 700; cursor: pointer; }
    #score { margin-top: 10px; font-weight: 700; color: #1a2a6c; }
  </style>
</head>
<body>
  <div class="container">
    <a class="back" href="${backHref}">← Voltar para a lição ${lessonNumber}</a>
    <h1>Audio Dictation</h1>
    <p>Ouça os tópicos da lição e escreva exatamente o que escutar.</p>
    <div id="list"></div>
    <button class="btn" id="check" type="button">Verificar</button>
    <div id="score"></div>
  </div>

  <script>
    const items = ${JSON.stringify(topics)};
    const list = document.getElementById('list');

    items.forEach((text, index) => {
      const safe = text.replace(/"/g, '&quot;');
      const row = document.createElement('div');
      row.className = 'row';
      row.innerHTML = '<strong>' + (index + 1) + '.</strong><button class="play" data-text="' + safe + '">Ouvir</button><input class="inp" id="i' + index + '" data-a="' + text.toLowerCase().replace(/"/g, '') + '" placeholder="Digite o áudio">';
      list.appendChild(row);
    });

    document.querySelectorAll('.play').forEach((button) => {
      button.onclick = () => {
        if (!('speechSynthesis' in window)) return;
        speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(button.dataset.text);
        utterance.lang = 'en-US';
        utterance.rate = 0.85;
        speechSynthesis.speak(utterance);
      };
    });

    document.getElementById('check').onclick = () => {
      let points = 0;
      items.forEach((_, index) => {
        const input = document.getElementById('i' + index);
        const ok = input.value.trim().toLowerCase() === input.dataset.a;
        input.classList.remove('ok', 'bad');
        input.classList.add(ok ? 'ok' : 'bad');
        if (ok) points += 1;
      });
      document.getElementById('score').textContent = 'Pontuação: ' + points + ' / ' + items.length;
    };
  </script>
</body>
</html>
`;
}

function buildQuizData(grammar, vocab) {
  const allTopics = [...grammar, ...vocab];
  const data = [];

  grammar.forEach((topic, index) => {
    const options = findOptions(topic, grammar, 3);
    data.push({
      q: `Grammar ${index + 1}: qual é o tópico da unidade?`,
      options,
      answer: options.indexOf(topic)
    });
  });

  vocab.forEach((topic, index) => {
    const options = findOptions(topic, vocab, 3);
    data.push({
      q: `Vocabulary ${index + 1}: qual é o tópico da unidade?`,
      options,
      answer: options.indexOf(topic)
    });
  });

  data.push(
    {
      q: `Grammar da unidade (${grammar[0]}): qual frase está na forma afirmativa?`,
      options: ['She studies every day.', 'She does not studies every day.', 'Does she studies every day?'],
      answer: 0
    },
    {
      q: `Grammar da unidade (${grammar[1]}): qual frase está na forma negativa correta?`,
      options: ['He not work on Mondays.', 'He does not work on Mondays.', 'He does not works on Mondays.'],
      answer: 1
    },
    {
      q: `Grammar da unidade (${grammar[2]}): qual frase está na forma interrogativa correta?`,
      options: ['You like tea?', 'Do you like tea?', 'Does you like tea?'],
      answer: 1
    },
    {
      q: 'Qual frase está correta?',
      options: ['They goes to school at 8.', 'They go to school at 8.', 'They going to school at 8.'],
      answer: 1
    }
  );

  const oddOneA = shuffle(vocab).slice(0, 2);
  const oddA = shuffle(grammar)[0];
  const oddOptionsA = shuffle([...oddOneA, oddA]);
  data.push({
    q: 'Odd one out (Vocabulary): qual opção NÃO é tópico de vocabulário desta unidade?',
    options: oddOptionsA,
    answer: oddOptionsA.indexOf(oddA)
  });

  const oddOneB = shuffle(vocab).slice(2, 4);
  const oddB = shuffle(grammar)[1] || shuffle(grammar)[0];
  const oddOptionsB = shuffle([...oddOneB, oddB]);
  data.push({
    q: 'Odd one out (Vocabulary): marque o intruso.',
    options: oddOptionsB,
    answer: oddOptionsB.indexOf(oddB)
  });

  const grammarFromUnit = grammar[0];
  const grammarOptions = findOptions(grammarFromUnit, allTopics, 3);
  data.push({
    q: 'Múltipla escolha: qual item pertence à gramática desta unidade?',
    options: grammarOptions,
    answer: grammarOptions.indexOf(grammarFromUnit)
  });

  const vocabFromUnit = vocab[0];
  const vocabOptions = findOptions(vocabFromUnit, allTopics, 3);
  data.push({
    q: 'Múltipla escolha: qual item pertence ao vocabulário desta unidade?',
    options: vocabOptions,
    answer: vocabOptions.indexOf(vocabFromUnit)
  });

  return data;
}

function buildFinalQuizData(grammar, vocab) {
  const grammarPool = [...grammar];
  const vocabPool = [...vocab];
  const allTopics = [...grammar, ...vocab];
  const data = [];

  grammar.forEach((topic, index) => {
    const options = findOptions(topic, grammarPool, 3);
    data.push({
      q: `Você precisa revisar Grammar ${index + 1}. Qual tópico escolher?`,
      options,
      answer: options.indexOf(topic)
    });
  });

  vocab.forEach((topic, index) => {
    const options = findOptions(topic, vocabPool, 3);
    data.push({
      q: `Você precisa revisar Vocabulary ${index + 1}. Qual tópico escolher?`,
      options,
      answer: options.indexOf(topic)
    });
  });

  data.push(
    {
      q: 'Escolha a negativa correta de: "She watches TV at night."',
      options: ['She doesn\'t watch TV at night.', 'She don\'t watch TV at night.', 'She doesn\'t watches TV at night.'],
      answer: 0
    },
    {
      q: 'Escolha a pergunta correta de: "He plays the guitar."',
      options: ['Does he play the guitar?', 'Do he play the guitar?', 'Does he plays the guitar?'],
      answer: 0
    },
    {
      q: 'Qual frase está na forma afirmativa correta?',
      options: ['My sister work downtown.', 'My sister works downtown.', 'My sister does work downtowns.'],
      answer: 1
    },
    {
      q: 'Qual frase está incorreta?',
      options: ['Do they study at night?', 'She doesn\'t likes coffee.', 'We do not travel in July.'],
      answer: 1
    },
    {
      q: 'Qual frase está correta?',
      options: ['Does your friends live here?', 'Do your friends live here?', 'Do your friends lives here?'],
      answer: 1
    }
  );

  const oddOneA = shuffle(vocab).slice(0, 2);
  const oddA = shuffle(grammar)[0];
  const oddOptionsA = shuffle([...oddOneA, oddA]);
  data.push({
    q: 'Odd one out (Vocabulary): qual opção é o intruso?',
    options: oddOptionsA,
    answer: oddOptionsA.indexOf(oddA)
  });

  const oddOneB = shuffle(vocab).slice(2, 4);
  const oddB = shuffle(grammar)[1] || shuffle(grammar)[0];
  const oddOptionsB = shuffle([...oddOneB, oddB]);
  data.push({
    q: 'Odd one out (Vocabulary): qual opção NÃO pertence ao vocabulário?',
    options: oddOptionsB,
    answer: oddOptionsB.indexOf(oddB)
  });

  const vocabFromUnit = vocab[vocab.length - 1];
  const vocabOptions = findOptions(vocabFromUnit, allTopics, 3);
  data.push({
    q: 'Múltipla escolha: qual tópico pertence ao vocabulário desta unidade?',
    options: vocabOptions,
    answer: vocabOptions.indexOf(vocabFromUnit)
  });

  return data;
}

function regenerateLesson(lessonNumber) {
  const { grammar, vocab } = parseLessonTopics(lessonNumber);
  const combinedTopics = [...grammar, ...vocab];

  const activitiesDir = path.join(lessonsRoot, 'activities', `lesson${lessonNumber}`);

  const quizData = buildQuizData(grammar, vocab);
  const finalQuizData = buildFinalQuizData(grammar, vocab);

  fs.writeFileSync(
    path.join(activitiesDir, `cloze${lessonNumber}.html`),
    renderClozePage(lessonNumber, combinedTopics),
    'utf8'
  );

  fs.writeFileSync(
    path.join(activitiesDir, `match${lessonNumber}.html`),
    renderMatchPage(lessonNumber, grammar, vocab),
    'utf8'
  );

  fs.writeFileSync(
    path.join(activitiesDir, `dictation${lessonNumber}.html`),
    renderDictationPage(lessonNumber, combinedTopics),
    'utf8'
  );

  fs.writeFileSync(
    path.join(activitiesDir, `quiz${lessonNumber}.html`),
    renderQuizPage({
      lessonNumber,
      title: 'Quiz Show',
      heading: 'Quiz Show',
      dataArrayName: 'quizData',
      data: quizData
    }),
    'utf8'
  );

  fs.writeFileSync(
    path.join(activitiesDir, `final_quiz${lessonNumber}.html`),
    renderQuizPage({
      lessonNumber,
      title: 'Final Quiz',
      heading: 'Final Quiz',
      dataArrayName: 'finalData',
      data: finalQuizData
    }),
    'utf8'
  );
}

const startArg = Number(process.argv[2]);
const endArg = Number(process.argv[3]);

const startLesson = Number.isInteger(startArg) ? startArg : 3;
const endLesson = Number.isInteger(endArg) ? endArg : 12;

if (startLesson > endLesson) {
  throw new Error('Intervalo invalido: lesson inicial maior que a final.');
}

for (let lesson = startLesson; lesson <= endLesson; lesson += 1) {
  regenerateLesson(lesson);
}

console.log(`Praticas regeneradas para lessons ${startLesson}-${endLesson}.`);
