const fs = require('fs');
const path = require('path');

const base = 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons';

const data = {
  2: {
    topics: [
      ['Months of the year', [
        ['January', 'janeiro'], ['February', 'fevereiro'], ['March', 'marco'], ['April', 'abril'],
        ['May', 'maio'], ['June', 'junho'], ['July', 'julho'], ['August', 'agosto'],
        ['September', 'setembro'], ['October', 'outubro'], ['November', 'novembro'], ['December', 'dezembro']
      ]],
      ['Clothes and accessories', [
        ['T-shirt', 'camiseta'], ['Shirt', 'camisa'], ['Jeans', 'calca jeans'], ['Jacket', 'jaqueta'],
        ['Dress', 'vestido'], ['Skirt', 'saia'], ['Shoes', 'sapatos'], ['Sneakers', 'tenis'],
        ['Hat', 'chapeu'], ['Belt', 'cinto'], ['Socks', 'meias'], ['Scarf', 'cachecol']
      ]],
      ['Travel phrases', [
        ['book a ticket', 'reservar passagem'], ['check in', 'fazer check-in'], ['board the plane', 'embarcar no aviao'], ['miss a flight', 'perder um voo'],
        ['carry-on bag', 'bagagem de mao'], ['passport control', 'controle de passaporte'], ['window seat', 'assento na janela'], ['departure gate', 'portao de embarque'],
        ['return ticket', 'passagem de volta'], ['travel insurance', 'seguro viagem']
      ]],
      ['Hotels and accommodation', [
        ['hotel room', 'quarto de hotel'], ['reception desk', 'balcao de recepcao'], ['single room', 'quarto solteiro'], ['double room', 'quarto duplo'],
        ['check-out time', 'horario de check-out'], ['room service', 'servico de quarto'], ['book a room', 'reservar quarto'], ['key card', 'cartao-chave'],
        ['breakfast included', 'cafe da manha incluso'], ['air conditioning', 'ar-condicionado']
      ]],
      ['Regular verbs (daily routine)', [
        ['work', 'trabalhar'], ['study', 'estudar'], ['cook', 'cozinhar'], ['clean', 'limpar'],
        ['watch', 'assistir'], ['play', 'jogar / tocar'], ['visit', 'visitar'], ['walk', 'caminhar'],
        ['talk', 'conversar'], ['listen', 'ouvir']
      ]],
      ['Irregular verbs (past forms)', [
        ['go - went', 'ir - foi'], ['have - had', 'ter - teve'], ['do - did', 'fazer - fez'], ['see - saw', 'ver - viu'],
        ['come - came', 'vir - veio'], ['get - got', 'conseguir - conseguiu'], ['eat - ate', 'comer - comeu'], ['drink - drank', 'beber - bebeu'],
        ['take - took', 'pegar - pegou'], ['write - wrote', 'escrever - escreveu']
      ]]
    ]
  },
  3: {
    topics: [
      ['Jobs and workplaces', [
        ['teacher', 'professor(a)'], ['engineer', 'engenheiro(a)'], ['nurse', 'enfermeiro(a)'], ['developer', 'desenvolvedor(a)'],
        ['office', 'escritorio'], ['factory', 'fabrica'], ['hospital', 'hospital'], ['school', 'escola'],
        ['meeting', 'reuniao'], ['schedule', 'agenda']
      ]],
      ['Technology and internet', [
        ['website', 'site'], ['app', 'aplicativo'], ['download', 'baixar'], ['upload', 'enviar'],
        ['password', 'senha'], ['wifi', 'wi-fi'], ['browser', 'navegador'], ['account', 'conta'],
        ['privacy', 'privacidade'], ['update', 'atualizacao']
      ]],
      ['Health and body', [
        ['headache', 'dor de cabeca'], ['stomachache', 'dor de estomago'], ['cough', 'tosse'], ['fever', 'febre'],
        ['medicine', 'remedio'], ['doctor', 'medico'], ['nurse', 'enfermeiro(a)'], ['exercise', 'exercicio'],
        ['sleep', 'sono'], ['healthy', 'saudavel']
      ]],
      ['Food and cooking', [
        ['recipe', 'receita'], ['ingredients', 'ingredientes'], ['fry', 'fritar'], ['boil', 'ferver'],
        ['bake', 'assar'], ['chop', 'picar'], ['salt', 'sal'], ['pepper', 'pimenta'],
        ['pan', 'frigideira'], ['oven', 'forno']
      ]],
      ['City places and transport', [
        ['bus stop', 'ponto de onibus'], ['subway', 'metro'], ['train station', 'estacao de trem'], ['traffic light', 'semaforo'],
        ['crosswalk', 'faixa de pedestres'], ['bridge', 'ponte'], ['square', 'praca'], ['museum', 'museu'],
        ['library', 'biblioteca'], ['airport', 'aeroporto']
      ]],
      ['Weather and seasons', [
        ['sunny', 'ensolarado'], ['cloudy', 'nublado'], ['rainy', 'chuvoso'], ['windy', 'ventando'],
        ['storm', 'tempestade'], ['hot', 'quente'], ['cold', 'frio'], ['spring', 'primavera'],
        ['summer', 'verao'], ['winter', 'inverno']
      ]]
    ]
  },
  4: {
    topics: [
      ['House and furniture', [
        ['living room', 'sala de estar'], ['bedroom', 'quarto'], ['kitchen', 'cozinha'], ['bathroom', 'banheiro'],
        ['sofa', 'sofa'], ['table', 'mesa'], ['chair', 'cadeira'], ['bed', 'cama'],
        ['wardrobe', 'guarda-roupa'], ['mirror', 'espelho']
      ]],
      ['Shopping and money', [
        ['price', 'preco'], ['discount', 'desconto'], ['cash', 'dinheiro'], ['credit card', 'cartao de credito'],
        ['change', 'troco'], ['receipt', 'recibo'], ['wallet', 'carteira'], ['expensive', 'caro'],
        ['cheap', 'barato'], ['store', 'loja']
      ]],
      ['Education and school', [
        ['classroom', 'sala de aula'], ['homework', 'lição de casa'], ['exam', 'prova'], ['grade', 'nota'],
        ['notebook', 'caderno'], ['pen', 'caneta'], ['student', 'estudante'], ['teacher', 'professor(a)'],
        ['lesson', 'aula'], ['break', 'intervalo']
      ]],
      ['Emotions and personality', [
        ['happy', 'feliz'], ['sad', 'triste'], ['angry', 'bravo'], ['excited', 'animado'],
        ['calm', 'calmo'], ['friendly', 'amigavel'], ['shy', 'timido'], ['confident', 'confiante'],
        ['patient', 'paciente'], ['creative', 'criativo']
      ]],
      ['Environment and nature', [
        ['forest', 'floresta'], ['river', 'rio'], ['mountain', 'montanha'], ['beach', 'praia'],
        ['pollution', 'poluicao'], ['recycle', 'reciclar'], ['plastic', 'plastico'], ['energy', 'energia'],
        ['planet', 'planeta'], ['climate', 'clima']
      ]],
      ['Sports and fitness', [
        ['soccer', 'futebol'], ['basketball', 'basquete'], ['swimming', 'natacao'], ['running', 'corrida'],
        ['gym', 'academia'], ['coach', 'tecnico'], ['team', 'time'], ['score', 'placar'],
        ['training', 'treino'], ['competition', 'competicao']
      ]]
    ]
  },
  5: {
    topics: [
      ['Communication and media', [
        ['news', 'noticias'], ['headline', 'manchete'], ['podcast', 'podcast'], ['interview', 'entrevista'],
        ['message', 'mensagem'], ['call', 'ligacao'], ['email', 'e-mail'], ['social media', 'rede social'],
        ['comment', 'comentario'], ['share', 'compartilhar']
      ]],
      ['Work meetings', [
        ['agenda', 'pauta'], ['deadline', 'prazo'], ['project', 'projeto'], ['report', 'relatorio'],
        ['feedback', 'feedback'], ['presentation', 'apresentacao'], ['proposal', 'proposta'], ['teamwork', 'trabalho em equipe'],
        ['task', 'tarefa'], ['goal', 'meta']
      ]],
      ['Travel problems', [
        ['delay', 'atraso'], ['cancelled', 'cancelado'], ['lost luggage', 'bagagem perdida'], ['wrong platform', 'plataforma errada'],
        ['full flight', 'voo lotado'], ['no vacancy', 'sem vagas'], ['refund', 'reembolso'], ['complaint', 'reclamacao'],
        ['queue', 'fila'], ['traffic jam', 'engarrafamento']
      ]],
      ['Culture and entertainment', [
        ['concert', 'show'], ['theater', 'teatro'], ['movie theater', 'cinema'], ['festival', 'festival'],
        ['artist', 'artista'], ['painting', 'pintura'], ['song', 'musica'], ['book', 'livro'],
        ['review', 'resenha'], ['ticket', 'ingresso']
      ]],
      ['Crime and law basics', [
        ['police officer', 'policial'], ['law', 'lei'], ['court', 'tribunal'], ['judge', 'juiz(a)'],
        ['lawyer', 'advogado(a)'], ['robbery', 'roubo'], ['theft', 'furto'], ['evidence', 'evidencia'],
        ['witness', 'testemunha'], ['safety', 'seguranca']
      ]],
      ['Common phrasal verbs', [
        ['wake up', 'acordar'], ['turn on', 'ligar'], ['turn off', 'desligar'], ['look for', 'procurar'],
        ['find out', 'descobrir'], ['give up', 'desistir'], ['pick up', 'pegar'], ['put on', 'vestir'],
        ['take off', 'tirar (roupa)'], ['come back', 'voltar']
      ]]
    ]
  },
  6: {
    topics: [
      ['Past time expressions', [
        ['yesterday', 'ontem'], ['last night', 'ontem a noite'], ['last week', 'semana passada'], ['last month', 'mes passado'],
        ['two days ago', 'ha dois dias'], ['in 2020', 'em 2020'], ['when I was a child', 'quando eu era crianca'], ['this morning', 'esta manha'],
        ['a few minutes ago', 'ha alguns minutos'], ['earlier', 'mais cedo']
      ]],
      ['Storytelling verbs', [
        ['arrive', 'chegar'], ['leave', 'sair'], ['start', 'comecar'], ['finish', 'terminar'],
        ['decide', 'decidir'], ['remember', 'lembrar'], ['explain', 'explicar'], ['ask', 'perguntar'],
        ['answer', 'responder'], ['happen', 'acontecer']
      ]],
      ['Relationships and social life', [
        ['friendship', 'amizade'], ['neighbor', 'vizinho(a)'], ['colleague', 'colega'], ['partner', 'parceiro(a)'],
        ['invitation', 'convite'], ['party', 'festa'], ['chat', 'bate-papo'], ['support', 'apoio'],
        ['trust', 'confianca'], ['respect', 'respeito']
      ]],
      ['Directions and maps', [
        ['turn left', 'vire a esquerda'], ['turn right', 'vire a direita'], ['go straight', 'siga em frente'], ['next to', 'ao lado de'],
        ['between', 'entre'], ['across from', 'em frente a'], ['corner', 'esquina'], ['block', 'quarteirao'],
        ['map', 'mapa'], ['route', 'rota']
      ]],
      ['Useful collocations review', [
        ['make a decision', 'tomar uma decisao'], ['take a break', 'fazer uma pausa'], ['have lunch', 'almocar'], ['do homework', 'fazer licao'],
        ['go shopping', 'ir as compras'], ['pay attention', 'prestar atencao'], ['tell a story', 'contar uma historia'], ['give advice', 'dar conselho'],
        ['catch a bus', 'pegar onibus'], ['miss a chance', 'perder chance']
      ]],
      ['Final vocabulary review', [
        ['confidence', 'confianca'], ['practice', 'pratica'], ['fluency', 'fluencia'], ['accuracy', 'precisao'],
        ['pronunciation', 'pronuncia'], ['grammar', 'gramatica'], ['vocabulary', 'vocabulario'], ['listening', 'escuta'],
        ['speaking', 'fala'], ['revision', 'revisao']
      ]]
    ]
  }
};

function esc(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function slugifyWord(text) {
  return text
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

function buildVocabQuiz(topic, words) {
  const fallback = [
    ['example', 'exemplo'],
    ['practice', 'pratica'],
    ['review', 'revisao']
  ];
  const base = words.slice(0, 3);
  while (base.length < 3) base.push(fallback[base.length]);

  const q1 = {
    q: `How do you say "${base[0][1]}" in English?`,
    opts: [base[1][0], base[0][0], base[2][0]],
    ans: 1
  };

  const q2 = {
    q: `What is the meaning of "${base[1][0]}" in Portuguese?`,
    opts: [base[2][1], base[1][1], base[0][1]],
    ans: 1
  };

  let q3 = {
    q: `Choose the correct translation for "${base[2][0]}".`,
    opts: [base[0][1], base[2][1], base[1][1]],
    ans: 1
  };

  if (/month/i.test(topic)) {
    q3 = {
      q: "Which month is Brazil's Independence Day?",
      opts: ['September', 'June', 'December'],
      ans: 0
    };
  } else if (/color/i.test(topic)) {
    q3 = {
      q: 'What color do people commonly wear at a funeral?',
      opts: ['Black', 'Pink', 'Orange'],
      ans: 0
    };
  } else if (/clothes|accessories/i.test(topic)) {
    q3 = {
      q: 'If it is cold, what is the best choice?',
      opts: ['T-shirt and shorts', 'A jacket or coat', 'Flip-flops only'],
      ans: 1
    };
  }

  return [q1, q2, q3];
}

function pageHtml(lesson, unit, topic, words) {
  const cards = words.map(([en, pt]) => `
            <article class="vocab-card">
                <h3>${esc(en)}</h3>
                <p>${esc(pt)}</p>
                <img class="vocab-image" src="images/vocab${unit}/${slugifyWord(en)}.png" alt="${esc(en)}" onerror="this.onerror=null;this.src='https://via.placeholder.com/420x240/f2f4f8/1a2a6c?text=Vocabulary';">
                <button class="speak-btn" type="button" data-text="${esc(en)}"><i class="fas fa-volume-up"></i> Ouvir</button>
            </article>`).join('');

  const quiz = buildVocabQuiz(topic, words);

  const quizHtml = quiz.map((q, i) => `
            <div class="quiz-question">
                <p>${i + 1}) ${esc(q.q)}</p>
                <div class="quiz-options">
                    ${q.opts.map((opt, j) => `<label><input type="radio" name="q${i + 1}" value="${j}"> ${esc(opt)}</label>`).join('')}
                </div>
            </div>`).join('');

  return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ingles ${lesson} - Vocabulario ${unit}</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        body { background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d); min-height: 100vh; padding: 20px; color: #333; }
        .container { max-width: 1100px; margin: 0 auto; }
        .back-btn { display: inline-flex; gap: 8px; align-items: center; text-decoration: none; color: white; background: rgba(255,255,255,0.2); padding: 10px 18px; border-radius: 999px; margin-bottom: 20px; }
        .card { background: rgba(255,255,255,.96); border-radius: 18px; padding: 28px; box-shadow: 0 12px 24px rgba(0,0,0,.2); }
        h1 { color: #b21f1f; margin-bottom: 8px; }
        .subtitle { color: #666; margin-bottom: 18px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 14px; }
        .vocab-card { background: #fff; border: 1px solid #eee; border-radius: 12px; padding: 12px; }
        .vocab-card h3 { color: #b21f1f; margin-bottom: 6px; font-size: 1.05rem; }
        .vocab-card p { color: #666; margin-bottom: 10px; font-size: 0.95rem; }
        .vocab-image { width: 100%; height: 120px; object-fit: cover; border: 1px solid #eee; border-radius: 10px; background: #fff; margin-bottom: 10px; }
        .speak-btn { border: none; background: #1a2a6c; color: #fff; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: 700; }
        .quiz { margin-top: 18px; background: #f8f9fa; border-radius: 12px; padding: 14px; }
        .quiz-question { margin-bottom: 10px; }
        .quiz-options label { display: block; margin: 6px 0; }
        .quiz-btn { border: none; background: #008B8B; color: #fff; padding: 10px 14px; border-radius: 8px; font-weight: 700; cursor: pointer; }
        .quiz-result { margin-top: 10px; font-weight: 700; }
    </style>
</head>
<body>
<div class="container">
    <a href="../../lesson${lesson}.html" class="back-btn"><i class="fas fa-arrow-left"></i> Voltar para Ingles ${lesson}</a>
    <div class="card">
        <h1>Vocabulario ${unit}</h1>
        <p class="subtitle">Tema unico: ${esc(topic)}.</p>
        <div class="grid">${cards}
        </div>

        <div class="quiz">
            <h3>Mini Quiz da Unidade</h3>
            ${quizHtml}
            <button class="quiz-btn" id="check">Corrigir</button>
            <div class="quiz-result" id="res"></div>
        </div>
    </div>
</div>

<script>
    for (const btn of document.querySelectorAll('.speak-btn')) {
        btn.addEventListener('click', () => {
            const text = btn.getAttribute('data-text');
            if (!('speechSynthesis' in window)) return;
            speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(text);
            u.lang = 'en-US';
            u.rate = 0.9;
            speechSynthesis.speak(u);
        });
    }

    const answers = ${JSON.stringify(quiz.map(q => q.ans))};
    document.getElementById('check').onclick = () => {
        let score = 0;
        for (let i = 0; i < answers.length; i++) {
            const checked = document.querySelector('input[name="q' + (i + 1) + '"]:checked');
            if (!checked) {
                document.getElementById('res').textContent = 'Responda todas as questoes.';
                return;
            }
            if (Number(checked.value) === answers[i]) score++;
        }
        document.getElementById('res').textContent = 'Resultado: ' + score + '/' + answers.length;
    };
</script>
</body>
</html>`;
}

for (const lesson of Object.keys(data).map(Number)) {
  const lessonFile = path.join(base, `lesson${lesson}.html`);
  let lessonHtml = fs.readFileSync(lessonFile, 'utf8');

  for (let unit = 1; unit <= 6; unit++) {
    const [topic, words] = data[lesson].topics[unit - 1];
    const vocabFile = path.join(base, 'activities', `lesson${lesson}`, `vocab${unit}.html`);
    fs.writeFileSync(vocabFile, pageHtml(lesson, unit, topic, words), 'utf8');

    const itemRegex = new RegExp(`(<a href=\\"activities/lesson${lesson}/vocab${unit}\\.html\\" class=\\"lesson-link\\">\\s*<span>)([\\s\\S]*?)(<\\/span>)`);
    lessonHtml = lessonHtml.replace(itemRegex, `$1${unit}. ${topic}$3`);
  }

  fs.writeFileSync(lessonFile, lessonHtml, 'utf8');
}

console.log('Vocabulary lessons 2-6 refactored to one-topic-per-unit.');