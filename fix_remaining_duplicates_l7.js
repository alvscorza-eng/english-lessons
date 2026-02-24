const fs = require('fs');

const replacements = [
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab2.html',
    from: '<h3>two-factor authentication</h3><p>autenticacao de dois fatores</p><button class="audio-word" type="button" data-text="two-factor authentication">',
    to: '<h3>cybersecurity awareness</h3><p>conscientizacao em ciberseguranca</p><button class="audio-word" type="button" data-text="cybersecurity awareness">'
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab3.html',
    from: '<h3>healthy habit</h3><p>habito saudavel</p><button class="audio-word" type="button" data-text="healthy habit">',
    to: '<h3>immune system</h3><p>sistema imunologico</p><button class="audio-word" type="button" data-text="immune system">',
    replaceLast: true
  },
  {
    file: 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities/lesson7/vocab4.html',
    from: '<h3>waste reduction</h3><p>reducao de residuos</p><button class="audio-word" type="button" data-text="waste reduction">',
    to: '<h3>eco-friendly habits</h3><p>habitos ecologicos</p><button class="audio-word" type="button" data-text="eco-friendly habits">',
    replaceLast: true
  }
];

for (const r of replacements) {
  let html = fs.readFileSync(r.file, 'utf8');
  if (r.replaceLast) {
    const idx = html.lastIndexOf(r.from);
    if (idx !== -1) {
      html = html.slice(0, idx) + r.to + html.slice(idx + r.from.length);
    }
  } else {
    html = html.replace(r.from, r.to);
  }
  fs.writeFileSync(r.file, html, 'utf8');
}

console.log('Patched remaining duplicates in lesson7 vocab files.');
