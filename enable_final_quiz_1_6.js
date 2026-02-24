const fs = require('fs');
const path = require('path');

const base = 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons';

for (let n = 1; n <= 6; n++) {
  const activityDir = path.join(base, 'activities', `lesson${n}`);
  const quizFile = path.join(activityDir, `quiz${n}.html`);
  const finalFile = path.join(activityDir, `final_quiz${n}.html`);

  if (!fs.existsSync(quizFile)) {
    console.log(`quiz${n}.html nao encontrado`);
    continue;
  }

  let quizContent = fs.readFileSync(quizFile, 'utf8');
  quizContent = quizContent.replace(`<title>Quiz Show - Lesson ${n}</title>`, `<title>Final Quiz - Lesson ${n}</title>`);
  quizContent = quizContent.replace('<h1>Quiz Show</h1>', '<h1>Final Quiz</h1>');
  quizContent = quizContent.replace('const quizData = [', 'const quizData = [\n            // TODO: personalize este banco para nao repetir exatamente o Quiz da Unidade\n');
  fs.writeFileSync(finalFile, quizContent, 'utf8');

  const lessonFile = path.join(base, `lesson${n}.html`);
  if (!fs.existsSync(lessonFile)) continue;
  let lessonContent = fs.readFileSync(lessonFile, 'utf8');

  if (!lessonContent.includes(`activities/lesson${n}/final_quiz${n}.html`)) {
    const anchor = `                <a href="activities/lesson${n}/dictation${n}.html" class="btn-game btn-dictation">`;
    const insert = `                <a href="activities/lesson${n}/final_quiz${n}.html" class="btn-game btn-quiz">\n                    <i class="fas fa-graduation-cap"></i> Final Quiz\n                </a>\n`;

    const idx = lessonContent.indexOf(anchor);
    if (idx >= 0) {
      const endTag = lessonContent.indexOf('</a>', idx);
      if (endTag >= 0) {
        const insertPos = endTag + 4;
        lessonContent = lessonContent.slice(0, insertPos) + '\n' + insert + lessonContent.slice(insertPos);
      }
    }
  }

  fs.writeFileSync(lessonFile, lessonContent, 'utf8');
}

console.log('Final quiz habilitado para lessons 1-6.');