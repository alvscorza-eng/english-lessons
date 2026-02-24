const fs = require('fs');
const path = require('path');

const base = 'c:/Users/User/Desktop/English Study/EnglishHub/Lessons/activities';

const extras = {
  7: {
    1: [['job opening', 'vaga de emprego'], ['work-life balance', 'equilibrio entre trabalho e vida']],
    2: [['data breach', 'vazamento de dados'], ['cloud storage', 'armazenamento em nuvem']],
    3: [['balanced diet', 'dieta equilibrada'], ['mental health', 'saude mental']],
    4: [['carbon footprint', 'pegada de carbono'], ['renewable energy', 'energia renovavel']],
    5: [['take notes', 'fazer anotacoes'], ['set priorities', 'definir prioridades']],
    6: [['breaking news', 'ultima hora'], ['source reliability', 'confiabilidade da fonte']]
  },
  8: {
    1: [['market trend', 'tendencia de mercado'], ['business strategy', 'estrategia de negocios']],
    2: [['public transport', 'transporte publico'], ['pedestrian area', 'area de pedestres']],
    3: [['video call', 'videochamada'], ['networking event', 'evento de networking']],
    4: [['budget plan', 'planejamento de orcamento'], ['interest rate', 'taxa de juros']],
    5: [['assembly line', 'linha de montagem'], ['quality control', 'controle de qualidade']],
    6: [['user-friendly', 'facil de usar'], ['troubleshooting', 'solucao de problemas']]
  },
  9: {
    1: [['evidence-based', 'baseado em evidencias'], ['policy change', 'mudanca de politica']],
    2: [['online scam', 'golpe online'], ['identity theft', 'roubo de identidade']],
    3: [['job turnover', 'rotatividade'], ['remote workforce', 'forca de trabalho remota']],
    4: [['rapid growth', 'crescimento rapido'], ['heavy workload', 'carga pesada']],
    5: [['field research', 'pesquisa de campo'], ['key finding', 'descoberta principal']],
    6: [['risk assessment', 'avaliacao de risco'], ['contingency plan', 'plano de contingencia']]
  },
 10: {
    1: [['foreign policy', 'politica externa'], ['trade agreement', 'acordo comercial']],
    2: [['medical staff', 'equipe medica'], ['patient care', 'cuidados com o paciente']],
    3: [['exclusive content', 'conteudo exclusivo'], ['press release', 'comunicado de imprensa']],
    4: [['industry standard', 'padrao da industria'], ['best practice', 'boa pratica']],
    5: [['regulatory body', 'orgao regulador'], ['legal framework', 'arcabouco legal']],
    6: [['public concern', 'preocupacao publica'], ['long-term impact', 'impacto de longo prazo']]
  },
 11: {
    1: [['ethical dilemma', 'dilema etico'], ['informed consent', 'consentimento informado']],
    2: [['resource allocation', 'alocacao de recursos'], ['urban planning', 'planejamento urbano']],
    3: [['critical review', 'analise critica'], ['research gap', 'lacuna de pesquisa']],
    4: [['workflow optimization', 'otimizacao do fluxo'], ['performance metric', 'metrica de desempenho']],
    5: [['global challenge', 'desafio global'], ['humanitarian aid', 'ajuda humanitaria']],
    6: [['cross-check', 'verificacao cruzada'], ['clarify meaning', 'esclarecer significado']]
  },
 12: {
    1: [['to clarify further', 'para esclarecer melhor'], ['all things considered', 'considerando tudo']],
    2: [['counterargument', 'contra-argumento'], ['supporting evidence', 'evidencia de apoio']],
    3: [['stakeholder', 'parte interessada'], ['deliverable', 'entregavel']],
    4: [['reach a compromise', 'chegar a um acordo'], ['common ground', 'ponto em comum']],
    5: [['cultural nuance', 'nuance cultural'], ['social convention', 'convencao social']],
    6: [['lexical range', 'amplitude lexical'], ['self-correction', 'autocorrecao']]
  }
};

function escapeHtml(value) {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function card(en, pt) {
  return `<article class="vocab-card"><h3>${escapeHtml(en)}</h3><p>${escapeHtml(pt)}</p><button class="audio-word" type="button" data-text="${escapeHtml(en)}"><i class="fas fa-volume-up"></i> Ouvir</button></article>`;
}

let changed = 0;
for (let lesson = 7; lesson <= 12; lesson++) {
  for (let unit = 1; unit <= 6; unit++) {
    const filePath = path.join(base, `lesson${lesson}`, `vocab${unit}.html`);
    let html = fs.readFileSync(filePath, 'utf8');

    const count = (html.match(/<article class="vocab-card">/g) || []).length;
    if (count >= 10) continue;

    const insertPoint = '</div><div class="quiz">';
    const idx = html.indexOf(insertPoint);
    if (idx === -1) {
      console.log(`Skipped (grid end not found): ${filePath}`);
      continue;
    }

    const add = extras[lesson][unit].map(([en, pt]) => card(en, pt)).join('');
    html = html.slice(0, idx) + add + html.slice(idx);

    fs.writeFileSync(filePath, html, 'utf8');
    changed++;
  }
}

console.log(`Updated vocab files: ${changed}`);
