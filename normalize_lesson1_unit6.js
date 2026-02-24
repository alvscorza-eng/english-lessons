const fs = require('fs');
const path = require('path');

const base = 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons';
const act = path.join(base, 'activities', 'lesson1');

const g5 = path.join(act, 'grammar5.html');
const g6 = path.join(act, 'grammar6.html');
const v5 = path.join(act, 'vocab5.html');
const v6 = path.join(act, 'vocab6.html');

fs.copyFileSync(g5, g6);
fs.copyFileSync(v5, v6);

let g = fs.readFileSync(g6, 'utf8');
g = g.replace('Inglês 1 - Grammar: Simple Present (+, -, ?): I, you, we, they', 'Inglês 1 - Grammar: Review Unit 6 (A1 Foundations)');
g = g.replace('<h1>Simple Present</h1>', '<h1>Grammar 6 - Review</h1>');
g = g.replace('<p class="subtitle">Afirmativa, negativa e interrogativa com I, you, we, they</p>', '<p class="subtitle">Revisão integrada dos pontos essenciais da Lição 1</p>');
fs.writeFileSync(g6, g, 'utf8');

let v = fs.readFileSync(v6, 'utf8');
v = v.replace('Inglês 1 - Vocabulary 5', 'Inglês 1 - Vocabulary 6');
v = v.replace('<h1>Vocabulary 5</h1>', '<h1>Vocabulary 6 - Review</h1>');
v = v.replace('<p class="subtitle">Food and drink & common verb phrases 1</p>', '<p class="subtitle">Revisão final de vocabulário da Lição 1</p>');
fs.writeFileSync(v6, v, 'utf8');

console.log('Lesson1 unit6 normalized.');