const fs = require('fs');

function replaceLast(source, search, replacement) {
  const index = source.lastIndexOf(search);
  if (index === -1) return source;
  return source.slice(0, index) + replacement + source.slice(index + search.length);
}

const fixes = [
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab2.html',
    from: '<article class="vocab-card"><h3>data breach</h3><p>vazamento de dados</p><button class="audio-word" type="button" data-text="data breach"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>cyber attack</h3><p>ataque cibernetico</p><button class="audio-word" type="button" data-text="cyber attack"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab2.html',
    from: '<article class="vocab-card"><h3>cloud storage</h3><p>armazenamento em nuvem</p><button class="audio-word" type="button" data-text="cloud storage"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>two-factor authentication</h3><p>autenticacao de dois fatores</p><button class="audio-word" type="button" data-text="two-factor authentication"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab3.html',
    from: '<article class="vocab-card"><h3>balanced diet</h3><p>dieta equilibrada</p><button class="audio-word" type="button" data-text="balanced diet"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>healthy habit</h3><p>habito saudavel</p><button class="audio-word" type="button" data-text="healthy habit"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab4.html',
    from: '<article class="vocab-card"><h3>carbon footprint</h3><p>pegada de carbono</p><button class="audio-word" type="button" data-text="carbon footprint"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>waste reduction</h3><p>reducao de residuos</p><button class="audio-word" type="button" data-text="waste reduction"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab4.html',
    from: '<article class="vocab-card"><h3>renewable energy</h3><p>energia renovavel</p><button class="audio-word" type="button" data-text="renewable energy"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>green policy</h3><p>politica ambiental</p><button class="audio-word" type="button" data-text="green policy"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab6.html',
    from: '<article class="vocab-card"><h3>breaking news</h3><p>ultima hora</p><button class="audio-word" type="button" data-text="breaking news"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>editorial opinion</h3><p>opiniao editorial</p><button class="audio-word" type="button" data-text="editorial opinion"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson10/vocab1.html',
    from: '<article class="vocab-card"><h3>foreign policy</h3><p>politica externa</p><button class="audio-word" type="button" data-text="foreign policy"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>diplomatic ties</h3><p>lacos diplomaticos</p><button class="audio-word" type="button" data-text="diplomatic ties"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson10/vocab1.html',
    from: '<article class="vocab-card"><h3>trade agreement</h3><p>acordo comercial</p><button class="audio-word" type="button" data-text="trade agreement"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>peace negotiation</h3><p>negociacao de paz</p><button class="audio-word" type="button" data-text="peace negotiation"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson12/vocab3.html',
    from: '<article class="vocab-card"><h3>deliverable</h3><p>entregavel</p><button class="audio-word" type="button" data-text="deliverable"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>meeting agenda</h3><p>pauta da reuniao</p><button class="audio-word" type="button" data-text="meeting agenda"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson12/vocab6.html',
    from: '<article class="vocab-card"><h3>self-correction</h3><p>autocorrecao</p><button class="audio-word" type="button" data-text="self-correction"><i class="fas fa-volume-up"></i> Ouvir</button></article>',
    to: '<article class="vocab-card"><h3>progress tracking</h3><p>acompanhamento de progresso</p><button class="audio-word" type="button" data-text="progress tracking"><i class="fas fa-volume-up"></i> Ouvir</button></article>'
  }
];

let changed = 0;
for (const fix of fixes) {
  let html = fs.readFileSync(fix.file, 'utf8');
  const updated = replaceLast(html, fix.from, fix.to);
  if (updated !== html) {
    fs.writeFileSync(fix.file, updated, 'utf8');
    changed++;
  }
}

console.log(`Applied duplicate fixes: ${changed}/${fixes.length}`);
