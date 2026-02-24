const fs = require('fs');
const path = require('path');

const base = 'c:/Users/User/Desktop/English Study/EnglishHub';
const lessonsDir = path.join(base, 'Lessons');

const plans = {
  7: {
    subtitle: 'Consolidacao B1+: foco em present perfect, comparacoes e condicionais.',
    grammar: [
      'Present perfect vs simple past: experiencias e tempo definido',
      'Present perfect com for/since/already/yet/just',
      'Comparatives and superlatives em contexto real',
      'Quantifiers: much, many, few, little, enough e too',
      'Zero e first conditional para regras e previsoes',
      'Relative clauses: who, which, that, where'
    ],
    vocab: [
      'Work and careers: cargos, rotina e objetivos profissionais',
      'Technology and internet: ferramentas, apps e seguranca digital',
      'Health and lifestyle: sintomas, habitos e bem-estar',
      'Environment and sustainability: clima, consumo e impacto',
      'Education and study skills: aprendizagem, foco e planejamento',
      'News and current events: manchetes, opinioes e fatos'
    ]
  },
  8: {
    subtitle: 'Transicao B1+ para B2: hipotese, deducao e comunicacao mais precisa.',
    grammar: [
      'Second conditional: hipotese no presente/futuro',
      'Modal verbs of deduction: must, might, cant',
      'Passive voice no presente e no passado',
      'Reported speech: afirmacoes e mudanca de tempo verbal',
      'Gerunds vs infinitives apos verbos e expressoes',
      'Phrasal verbs: separaveis e inseparaveis',
    ],
    vocab: [
      'Travel problems and solutions: aeroportos, reservas e imprevistos',
      'Business meetings and negotiations: reunioes e acordos',
      'Crime and law: seguranca, regras e justica',
      'Media and social networks: conteudo, alcance e engajamento',
      'Nuanced feelings and reactions em conversacao',
      'High-frequency collocations para fluencia natural'
    ]
  },
  9: {
    subtitle: 'B2 em desenvolvimento: narrativa, naturalidade e estrategias de discurso.',
    grammar: [
      'Past perfect e narrative tenses para contar historias',
      'Used to, would e be used to: habitos e adaptacao',
      'Relative clauses defining e non-defining',
      'Question tags e enfase em conversas',
      'Indirect questions e formulacoes polidas',
      'Causative: have/get something done'
    ],
    vocab: [
      'Storytelling and sequencing language',
      'Housing and urban life: cidade, servicos e moradia',
      'Science and innovation: pesquisa e tecnologia',
      'Finance and money management no dia a dia',
      'Culture, arts and entertainment com opiniao critica',
      'Idioms essenciais para conversacao B2'
    ]
  },
  10: {
    subtitle: 'B2 consolidado: argumentacao, hipotese passada e linguagem formal.',
    grammar: [
      'Third conditional: hipotese irreal no passado',
      'Wish / If only com passado e past perfect',
      'Past modals: should have, could have, might have',
      'Advanced passives e estruturas impessoais',
      'Reported questions e reported commands',
      'Discourse markers para coesao oral e escrita'
    ],
    vocab: [
      'Global issues and geopolitics vocabulary',
      'Academic vocabulary base para leitura e debate',
      'Leadership and performance no trabalho',
      'Customer service and persuasion language',
      'Formal emails, meetings and presentations',
      'Debate and argumentation: concordar, discordar e justificar'
    ]
  },
  11: {
    subtitle: 'Entrada no C1: controle de estilo, enfase e sofisticacao gramatical.',
    grammar: [
      'Mixed conditionals em cenarios complexos',
      'Inversion for emphasis: never have I, rarely do we',
      'Cleft sentences: it is/what para foco informacional',
      'Advanced relative clauses com preposicoes',
      'Hedging language para opiniao cuidadosa',
      'Nominalization para escrita mais academica'
    ],
    vocab: [
      'Abstract nouns and conceptual language',
      'Advanced collocations para precisao lexical',
      'Metaphors and figurative expressions',
      'Policy and society: cidadania, direitos e deveres',
      'Research and data language para analise',
      'Essay connectors e organizacao argumentativa'
    ]
  },
  12: {
    subtitle: 'C1 basico: comunicacao avancada integrada para estudo e trabalho.',
    grammar: [
      'Complex sentence variety e subordinacao avancada',
      'Subjunctive e recomendacoes formais',
      'Advanced linking and cohesion strategies',
      'Register shift: formal vs informal com controle',
      'Error correction and proofreading strategies',
      'Final integrated review: B2 avancado para C1 basico'
    ],
    vocab: [
      'C1 conversation chunks para fluidez natural',
      'Academic discussions: concordancia e contra-argumento',
      'Professional communication em ambientes globais',
      'Problem-solving and negotiation language',
      'Cross-cultural communication and pragmatics',
      'Final lexical revision and fluency boosters'
    ]
  }
};

const vocabBank = {
  'Work and careers: cargos, rotina e objetivos profissionais': [['career path','plano de carreira'],['deadline','prazo final'],['promotion','promocao'],['colleague','colega de trabalho'],['salary raise','aumento salarial'],['job interview','entrevista de emprego'],['workload','carga de trabalho'],['skill set','conjunto de habilidades']],
  'Technology and internet: ferramentas, apps e seguranca digital': [['cloud storage','armazenamento em nuvem'],['password manager','gerenciador de senhas'],['data breach','vazamento de dados'],['two-factor authentication','autenticacao em dois fatores'],['user interface','interface do usuario'],['software update','atualizacao de software'],['bug report','relatorio de erro'],['privacy settings','configuracoes de privacidade']],
  'Health and lifestyle: sintomas, habitos e bem-estar': [['balanced diet','dieta equilibrada'],['sleep schedule','rotina de sono'],['mild headache','dor de cabeca leve'],['regular exercise','exercicio regular'],['stress management','gestao do estresse'],['hydration','hidratacao'],['medical checkup','check-up medico'],['healthy habit','habito saudavel']],
  'Environment and sustainability: clima, consumo e impacto': [['carbon footprint','pegada de carbono'],['renewable energy','energia renovavel'],['waste reduction','reducao de residuos'],['recycling bin','lixeira de reciclagem'],['water shortage','escassez de agua'],['public transport','transporte publico'],['sustainable product','produto sustentavel'],['climate policy','politica climatica']],
  'Education and study skills: aprendizagem, foco e planejamento': [['study plan','plano de estudos'],['active recall','recordacao ativa'],['time management','gestao do tempo'],['learning goal','meta de aprendizagem'],['revision session','sessao de revisao'],['practice test','teste pratico'],['focus block','bloco de foco'],['study routine','rotina de estudos']],
  'News and current events: manchetes, opinioes e fatos': [['breaking news','noticia de ultima hora'],['reliable source','fonte confiavel'],['eyewitness report','relato de testemunha'],['public opinion','opiniao publica'],['fact-check','checagem de fatos'],['headline','manchete'],['global event','evento global'],['news coverage','cobertura jornalistica']],
  'Travel problems and solutions: aeroportos, reservas e imprevistos': [['boarding pass','cartao de embarque'],['delayed flight','voo atrasado'],['missed connection','conexao perdida'],['booking confirmation','confirmacao de reserva'],['travel insurance','seguro viagem'],['lost luggage','bagagem perdida'],['check-in counter','balcao de check-in'],['refund request','pedido de reembolso']],
  'Business meetings and negotiations: reunioes e acordos': [['agenda item','item da pauta'],['key stakeholder','parte interessada principal'],['reach an agreement','chegar a um acordo'],['counteroffer','contraoferta'],['win-win solution','solucao ganha-ganha'],['action points','pontos de acao'],['follow-up meeting','reuniao de acompanhamento'],['negotiation strategy','estrategia de negociacao']],
  'Crime and law: seguranca, regras e justica': [['law enforcement','forcas de seguranca'],['legal advice','assessoria juridica'],['court hearing','audiencia judicial'],['safety measure','medida de seguranca'],['criminal record','antecedentes criminais'],['witness statement','depoimento de testemunha'],['cybercrime','crime cibernetico'],['legal rights','direitos legais']],
  'Media and social networks: conteudo, alcance e engajamento': [['content creator','criador de conteudo'],['engagement rate','taxa de engajamento'],['trending topic','topico em alta'],['target audience','publico-alvo'],['viral post','post viral'],['brand awareness','reconhecimento de marca'],['media coverage','cobertura da midia'],['comment section','secao de comentarios']],
  'Nuanced feelings and reactions em conversacao': [['relieved','aliviado'],['overwhelmed','sobrecarregado'],['concerned','preocupado'],['thrilled','empolgado'],['frustrated','frustrado'],['grateful','grato'],['hesitant','hesitante'],['satisfied','satisfeito']],
  'High-frequency collocations para fluencia natural': [['make a decision','tomar uma decisao'],['take responsibility','assumir responsabilidade'],['meet a deadline','cumprir um prazo'],['raise awareness','aumentar consciencia'],['reach a goal','atingir uma meta'],['give feedback','dar feedback'],['draw a conclusion','tirar uma conclusao'],['build trust','construir confianca']],
  'Storytelling and sequencing language': [['once upon a time','era uma vez'],['all of a sudden','de repente'],['in the meantime','enquanto isso'],['eventually','eventualmente'],['at first','a principio'],['in the end','no final'],['plot twist','reviravolta'],['turning point','ponto de virada']],
  'Housing and urban life: cidade, servicos e moradia': [['rental contract','contrato de aluguel'],['public amenities','servicos publicos'],['neighborhood safety','seguranca do bairro'],['housing market','mercado imobiliario'],['traffic congestion','congestionamento'],['cost of living','custo de vida'],['commute time','tempo de deslocamento'],['urban planning','planejamento urbano']],
  'Science and innovation: pesquisa e tecnologia': [['scientific breakthrough','avanco cientifico'],['research findings','resultados de pesquisa'],['clinical trial','ensaio clinico'],['prototype','prototipo'],['innovation hub','polo de inovacao'],['evidence-based','baseado em evidencias'],['laboratory test','teste de laboratorio'],['cutting-edge technology','tecnologia de ponta']],
  'Finance and money management no dia a dia': [['monthly budget','orcamento mensal'],['savings account','conta poupanca'],['interest rate','taxa de juros'],['debt repayment','quitacao de divida'],['financial goal','meta financeira'],['emergency fund','fundo de emergencia'],['cash flow','fluxo de caixa'],['smart spending','gasto inteligente']],
  'Culture, arts and entertainment com opiniao critica': [['art exhibition','exposicao de arte'],['live performance','apresentacao ao vivo'],['critical review','resenha critica'],['cultural heritage','patrimonio cultural'],['box office','bilheteria'],['audience response','reacao do publico'],['creative expression','expressao criativa'],['cultural exchange','intercambio cultural']],
  'Idioms essenciais para conversacao B2': [['break the ice','quebrar o gelo'],['hit the nail on the head','acertar em cheio'],['on the same page','estar alinhado'],['a piece of cake','muito facil'],['under the weather','indisposto'],['once in a blue moon','raramente'],['spill the beans','revelar segredo'],['take it with a grain of salt','desconfiar um pouco']],
  'Global issues and geopolitics vocabulary': [['international summit','cupula internacional'],['trade agreement','acordo comercial'],['foreign policy','politica externa'],['humanitarian aid','ajuda humanitaria'],['energy crisis','crise energetica'],['geopolitical tension','tensao geopolitica'],['diplomatic relations','relacoes diplomaticas'],['peace talks','negociacoes de paz']],
  'Academic vocabulary base para leitura e debate': [['hypothesis','hipotese'],['methodology','metodologia'],['findings','resultados'],['significant','significativo'],['evidence','evidencia'],['analysis','analise'],['framework','estrutura'],['implications','implicacoes']],
  'Leadership and performance no trabalho': [['set clear goals','definir metas claras'],['lead by example','liderar pelo exemplo'],['performance review','avaliacao de desempenho'],['delegate tasks','delegar tarefas'],['team alignment','alinhamento da equipe'],['conflict resolution','resolucao de conflitos'],['strategic thinking','pensamento estrategico'],['continuous improvement','melhoria continua']],
  'Customer service and persuasion language': [['customer loyalty','fidelidade do cliente'],['value proposition','proposta de valor'],['handle objections','lidar com objecoes'],['service recovery','recuperacao de servico'],['satisfaction survey','pesquisa de satisfacao'],['recommendation','recomendacao'],['personalized support','suporte personalizado'],['upsell strategy','estrategia de upsell']],
  'Formal emails, meetings and presentations': [['regarding your request','sobre sua solicitacao'],['please find attached','segue em anexo'],['key takeaway','principal conclusao'],['meeting minutes','ata da reuniao'],['action required','acao necessaria'],['thank you for your time','obrigado pelo seu tempo'],['clarify a point','esclarecer um ponto'],['presentation outline','roteiro da apresentacao']],
  'Debate and argumentation: concordar, discordar e justificar': [['I see your point','entendo seu ponto'],['I respectfully disagree','discordo respeitosamente'],['to justify this claim','para justificar esta afirmacao'],['strong evidence','evidencia forte'],['counterargument','contra-argumento'],['logical fallacy','falacia logica'],['reach common ground','chegar a um consenso'],['supporting argument','argumento de apoio']],
  'Abstract nouns and conceptual language': [['awareness','consciencia'],['resilience','resiliencia'],['accountability','responsabilidade'],['sustainability','sustentabilidade'],['credibility','credibilidade'],['integrity','integridade'],['adaptability','adaptabilidade'],['diversity','diversidade']],
  'Advanced collocations para precisao lexical': [['pose a threat','representar uma ameaca'],['draw attention to','chamar atencao para'],['play a crucial role','desempenhar papel crucial'],['bear in mind','ter em mente'],['gain insight','obter percepcao'],['meet expectations','atender expectativas'],['raise concerns','levantar preocupacoes'],['take into account','levar em conta']],
  'Metaphors and figurative expressions': [['the tip of the iceberg','a ponta do iceberg'],['a turning tide','uma mudanca de rumo'],['open a new chapter','abrir um novo capitulo'],['bridge the gap','reduzir a distancia'],['a double-edged sword','uma faca de dois gumes'],['light at the end of the tunnel','luz no fim do tunel'],['spark an idea','acender uma ideia'],['break new ground','desbravar terreno novo']],
  'Policy and society: cidadania, direitos e deveres': [['public policy','politica publica'],['civil rights','direitos civis'],['social welfare','bem-estar social'],['equal opportunity','igualdade de oportunidades'],['public accountability','responsabilizacao publica'],['community engagement','engajamento comunitario'],['citizen participation','participacao cidada'],['legal framework','arcabouco legal']],
  'Research and data language para analise': [['data set','conjunto de dados'],['statistical trend','tendencia estatistica'],['margin of error','margem de erro'],['reliable indicator','indicador confiavel'],['sample size','tamanho da amostra'],['correlation','correlacao'],['outlier','valor atipico'],['evidence-based conclusion','conclusao baseada em evidencias']],
  'Essay connectors e organizacao argumentativa': [['moreover','alem disso'],['however','no entanto'],['in contrast','em contraste'],['as a result','como resultado'],['on the one hand','por um lado'],['on the other hand','por outro lado'],['in conclusion','em conclusao'],['to sum up','em resumo']],
  'C1 conversation chunks para fluidez natural': [['from my perspective','da minha perspectiva'],['if I may add','se me permite acrescentar'],['to put it another way','em outras palavras'],['that being said','dito isso'],['as far as I am concerned','no que me diz respeito'],['to be fair','para ser justo'],['it is worth noting','vale ressaltar'],['at the end of the day','no fim das contas']],
  'Academic discussions: concordancia e contra-argumento': [['I partially agree','concordo parcialmente'],['that argument overlooks','esse argumento ignora'],['there is strong evidence that','ha forte evidencia de que'],['a possible counterpoint is','um possivel contraponto e'],['this claim lacks support','essa afirmacao carece de suporte'],['in academic terms','em termos academicos'],['nuanced interpretation','interpretacao nuanceada'],['robust argument','argumento robusto']],
  'Professional communication em ambientes globais': [['cross-functional team','equipe multifuncional'],['stakeholder alignment','alinhamento de stakeholders'],['project milestone','marco do projeto'],['deliverable','entregavel'],['time-sensitive request','solicitacao urgente'],['global standards','padroes globais'],['professional tone','tom profissional'],['clear expectations','expectativas claras']],
  'Problem-solving and negotiation language': [['identify root cause','identificar causa raiz'],['propose a solution','propor uma solucao'],['trade-off','compensacao'],['mutual benefit','beneficio mutuo'],['resolve conflict','resolver conflito'],['set boundaries','definir limites'],['reach consensus','alcançar consenso'],['implementation plan','plano de implementacao']],
  'Cross-cultural communication and pragmatics': [['cultural awareness','consciencia cultural'],['communication style','estilo de comunicacao'],['implicit meaning','significado implicito'],['context-sensitive','sensivel ao contexto'],['intercultural competence','competencia intercultural'],['avoid misunderstandings','evitar mal-entendidos'],['respectful language','linguagem respeitosa'],['social norms','normas sociais']],
  'Final lexical revision and fluency boosters': [['paraphrase effectively','parafrasear com eficacia'],['self-correction','autocorrecao'],['fluency strategy','estrategia de fluencia'],['range of vocabulary','amplitude de vocabulario'],['precision in meaning','precisao de significado'],['natural expression','expressao natural'],['communication confidence','confianca comunicativa'],['final review','revisao final']]
};

function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

function slugifyWord(text) {
  return text
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

function grammarExamples(topic) {
  const t = topic.toLowerCase();
  if (t.includes('present perfect')) return [
    ['I have lived here for five years.', 'Eu moro aqui ha cinco anos.'],
    ['She has just finished her report.', 'Ela acabou de terminar o relatorio.'],
    ['Have you ever visited London?', 'Voce ja visitou Londres?'],
    ['We have not seen that movie yet.', 'Nos ainda nao vimos esse filme.'],
    ['I saw him yesterday.', 'Eu o vi ontem.'],
    ['They have worked together since 2021.', 'Eles trabalham juntos desde 2021.']
  ];
  if (t.includes('conditional')) return [
    ['If I had more time, I would study abroad.', 'Se eu tivesse mais tempo, eu estudaria no exterior.'],
    ['If it rains, we will stay home.', 'Se chover, ficaremos em casa.'],
    ['If I were you, I would accept the offer.', 'Se eu fosse voce, aceitaria a proposta.'],
    ['If she had studied, she would have passed.', 'Se ela tivesse estudado, teria passado.'],
    ['If you heat ice, it melts.', 'Se voce aquece gelo, ele derrete.'],
    ['If they call, let me know.', 'Se eles ligarem, me avise.']
  ];
  if (t.includes('passive')) return [
    ['The email was sent yesterday.', 'O e-mail foi enviado ontem.'],
    ['This project is managed by Ana.', 'Este projeto e gerenciado pela Ana.'],
    ['The results will be announced tomorrow.', 'Os resultados serao anunciados amanha.'],
    ['The law was approved last year.', 'A lei foi aprovada no ano passado.'],
    ['A new bridge is being built.', 'Uma nova ponte esta sendo construida.'],
    ['The issue has been solved.', 'O problema foi resolvido.']
  ];
  if (t.includes('reported')) return [
    ['She said she was tired.', 'Ela disse que estava cansada.'],
    ['He told me he had finished.', 'Ele me disse que tinha terminado.'],
    ['They asked if I could help.', 'Eles perguntaram se eu podia ajudar.'],
    ['Maria said she would call later.', 'Maria disse que ligaria depois.'],
    ['The teacher told us to be quiet.', 'O professor nos disse para ficarmos em silencio.'],
    ['I asked where she lived.', 'Eu perguntei onde ela morava.']
  ];
  if (t.includes('relative')) return [
    ['The woman who called is my manager.', 'A mulher que ligou e minha gerente.'],
    ['This is the file that I needed.', 'Este e o arquivo que eu precisava.'],
    ['The city where I was born is very small.', 'A cidade onde nasci e muito pequena.'],
    ['My friend, who lives in Porto, is a designer.', 'Minha amiga, que mora no Porto, e designer.'],
    ['The app which we use is reliable.', 'O aplicativo que usamos e confiavel.'],
    ['The person to whom I spoke was helpful.', 'A pessoa com quem falei foi prestativa.']
  ];
  if (t.includes('inversion') || t.includes('cleft')) return [
    ['Never have I seen such a result.', 'Nunca vi um resultado assim.'],
    ['Rarely do we get this opportunity.', 'Raramente temos essa oportunidade.'],
    ['It was John who solved the issue.', 'Foi o John quem resolveu o problema.'],
    ['What I need is more data.', 'O que eu preciso e mais dados.'],
    ['Only then did I understand the problem.', 'So entao eu entendi o problema.'],
    ['Little did they know the impact.', 'Mal sabiam eles o impacto.']
  ];
  return [
    ['We use this structure in real communication.', 'Usamos esta estrutura em comunicacao real.'],
    ['The example shows form and meaning together.', 'O exemplo mostra forma e significado juntos.'],
    ['Try to notice the pattern in context.', 'Tente notar o padrao no contexto.'],
    ['This sentence sounds natural in conversation.', 'Esta frase soa natural em conversacao.'],
    ['Use this model to build your own sentence.', 'Use este modelo para criar sua propria frase.'],
    ['Practice aloud to gain fluency and accuracy.', 'Pratique em voz alta para ganhar fluencia e precisao.']
  ];
}

function grammarQuiz(topic) {
  const t = topic.toLowerCase();
  if (t.includes('present perfect')) {
    return [
      {q:'Choose the best option: I ___ here since 2020.',opts:['live','have lived','lived'],ans:1},
      {q:'Which sentence has a defined past time?',opts:['I have visited Rome.','I visited Rome last year.','I have just visited Rome last year.'],ans:1},
      {q:'Complete: She has not finished her task ___ .',opts:['yet','for','since'],ans:0}
    ];
  }
  if (t.includes('conditional')) {
    return [
      {q:'Second conditional form is:',opts:['if + present, will','if + past, would','if + past perfect, would have'],ans:1},
      {q:'Choose the zero conditional:',opts:['If you heat water, it boils.','If you heated water, it would boil.','If you had heated water, it would have boiled.'],ans:0},
      {q:'Complete: If it rains, we ___ at home.',opts:['stay','will stay','stayed'],ans:1}
    ];
  }
  if (t.includes('passive')) {
    return [
      {q:'Active: They built the bridge. Passive:',opts:['The bridge built by them.','The bridge was built.','The bridge is build.'],ans:1},
      {q:'Choose passive present simple:',opts:['The report is written daily.','They are writing the report.','The report wrote daily.'],ans:0},
      {q:'Passive future:',opts:['will be announced','will announced','is announce'],ans:0}
    ];
  }
  if (t.includes('reported')) {
    return [
      {q:'Direct: "I am tired." Reported:',opts:['She said she is tired.','She said she was tired.','She told I was tired.'],ans:1},
      {q:'Reported question: "Where do you live?"',opts:['He asked where I lived.','He asked where did I live.','He asked where I live?'],ans:0},
      {q:'Reported command: "Sit down."',opts:['He said me sit down.','He told me to sit down.','He asked me sit down.'],ans:1}
    ];
  }
  return [
    {q:'Choose the grammatically correct sentence.',opts:['This structure are useful.','This structure is useful.','This structure useful is.'],ans:1},
    {q:'Choose the best connector.',opts:['however','banana','yesterdayly'],ans:0},
    {q:'Select the sentence with natural word order.',opts:['Rarely we see this.','Rarely do we see this.','Rarely this we see.'],ans:1}
  ];
}

function unitQuizData(lesson, plan) {
  const g = plan.grammar;
  const v = plan.vocab;
  return [
    {q:'Main grammar focus in Unit 1?',opts:[g[0],g[3],g[5]],ans:0},
    {q:'Main grammar focus in Unit 2?',opts:[g[4],g[2],g[1]],ans:2},
    {q:'Main grammar focus in Unit 3?',opts:[g[3],g[2],g[0]],ans:1},
    {q:'Main grammar focus in Unit 4?',opts:[g[4],g[3],g[1]],ans:1},
    {q:'Main grammar focus in Unit 5?',opts:[g[5],g[4],g[2]],ans:1},
    {q:'Main grammar focus in Unit 6?',opts:[g[5],g[0],g[3]],ans:0},
    {q:'Vocabulary Unit 1 topic?',opts:[v[0],v[4],v[2]],ans:0},
    {q:'Vocabulary Unit 2 topic?',opts:[v[1],v[5],v[0]],ans:0},
    {q:'Vocabulary Unit 3 topic?',opts:[v[3],v[2],v[1]],ans:1},
    {q:'Vocabulary Unit 4 topic?',opts:[v[4],v[0],v[3]],ans:2},
    {q:'Vocabulary Unit 5 topic?',opts:[v[5],v[4],v[2]],ans:1},
    {q:'Vocabulary Unit 6 topic?',opts:[v[2],v[3],v[5]],ans:2},
    {q:'Best learning strategy for this lesson?',opts:['Ignore feedback','Practice with audio and quizzes','Study only translation'],ans:1},
    {q:'To improve speaking you should:',opts:['Read silently only','Speak examples aloud','Skip pronunciation'],ans:1},
    {q:'To improve retention you should:',opts:['Review in intervals','Study once a month','Avoid revision'],ans:0},
    {q:'Which task trains listening + spelling?',opts:['Dictation','Matching','Static reading'],ans:0},
    {q:'Which task trains grammar in context?',opts:['Fill in the Gaps','Only vocabulary cards','Image search'],ans:0},
    {q:'Which task tests integrated understanding?',opts:['Final quiz','Back button','Title'],ans:0},
    {q:'Lesson '+lesson+' target CEFR range?',opts:['A1 only','B1+ to C1 basic','A2 only'],ans:1},
    {q:'Best sequence to study?',opts:['Vocabulary -> Grammar -> Practice -> Final Quiz','Final quiz first only','Skip practice'],ans:0}
  ];
}

function finalQuizData(lesson, plan) {
  const g = plan.grammar;
  const v = plan.vocab;
  return [
    {q:'Which unit most likely covers this: "an unfinished action connected to now"?',opts:[g[0],g[2],g[5]],ans:0},
    {q:'You need to compare two products clearly. Which grammar unit helps most?',opts:[g[2],g[4],g[1]],ans:0},
    {q:'To report what someone said yesterday, which unit is most relevant?',opts:[g[3],g[0],g[2]],ans:0},
    {q:'To describe hypothetical situations, which unit should you review?',opts:[g[4],g[1],g[0]],ans:0},
    {q:'Which choice sounds most natural for final speaking practice?',opts:['Isolated words only','Chunks and collocations in full sentences','Silent grammar reading only'],ans:1},
    {q:'Which review plan is the most effective before the final test?',opts:['Do one activity once','Review errors, replay audio, and retry weak units','Skip practice and guess'],ans:1},
    {q:'If accuracy is low in dictation, what should you do first?',opts:['Increase speed only','Replay slowly and compare spelling patterns','Ignore spelling'],ans:1},
    {q:'Which activity best checks integrated understanding at the end?',opts:['Match only','Final quiz + error review','Open the lesson page only'],ans:1},
    {q:'Which vocabulary theme belongs to this lesson set?',opts:[v[1],v[0],v[2]],ans:0},
    {q:'You want better fluency in this lesson. Which path is best?',opts:['Vocabulary -> Grammar -> Dictation -> Final Quiz','Final Quiz -> Exit','Random activities without review'],ans:0},
    {q:'What is the best way to keep new vocabulary long-term?',opts:['One-time memorization','Spaced review + active recall + usage in context','No revision'],ans:1},
    {q:'Which result shows real progress?',opts:['Longer notes only','Higher accuracy and faster recall in tasks','More tabs opened'],ans:1},
    {q:'If you miss many listening items, the best correction is:',opts:['Skip listening next time','Replay, transcribe, then compare with answer','Change topic immediately'],ans:1},
    {q:'To prepare for B2/C1 communication, prioritize:',opts:['Connected speech and meaningful output','Word-by-word translation only','No speaking tasks'],ans:0},
    {q:'Which action is best right after finishing this final quiz?',opts:['Stop all study','Review wrong answers by unit and repeat weak tasks','Delete notes'],ans:1},
    {q:'Which combination gives balanced training?',opts:['Grammar + Vocabulary + Listening + Production','Vocabulary only','Grammar only'],ans:0},
    {q:'In lesson '+lesson+', the final objective is mainly to:',opts:['Collect random rules','Integrate skills with accuracy and fluency','Memorize disconnected lists'],ans:1},
    {q:'What should guide your next review cycle?',opts:['Units with most mistakes','Units you already mastered only','No data, just intuition'],ans:0},
    {q:'Which strategy improves speaking confidence the most?',opts:['Avoid speaking aloud','Practice aloud with correction and repetition','Read silently only'],ans:1},
    {q:'What is the strongest evidence that you are final-ready?',opts:['Consistent performance across quiz, dictation, and usage tasks','One lucky score only','Fast clicking'],ans:0}
  ];
}

function grammarPage(lesson, idx, topic) {
  const examples = grammarExamples(topic);
  const quiz = grammarQuiz(topic);
  const rows = examples.map((pair) => '<div class="sentence-row"><button class="audio-btn" type="button"><i class="fas fa-volume-up"></i></button><div class="english-text">'+esc(pair[0])+'</div><div class="translation-text">'+esc(pair[1])+'</div></div>').join('');
  const quizHtml = quiz.map((q, i) => '<div class="quiz-question"><p>'+(i+1)+') '+esc(q.q)+'</p><div class="quiz-options">'+q.opts.map((o,j)=>'<label><input type="radio" name="q'+(i+1)+'" value="'+j+'"> '+esc(o)+'</label>').join('')+'</div></div>').join('');
  return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Grammar '+idx+' - Lesson '+lesson+'</title><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"><style>*{box-sizing:border-box;margin:0;padding:0;font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);min-height:100vh;padding:20px;color:#333}.container{max-width:900px;margin:0 auto}header{text-align:center;margin-bottom:30px;padding:20px;position:relative}.back-btn{position:absolute;top:20px;left:0;color:#fff;text-decoration:none;font-size:1.05rem;display:flex;align-items:center;gap:8px;background:rgba(255,255,255,.15);padding:10px 18px;border-radius:50px}.grammar-card{background:rgba(255,255,255,.95);border-radius:18px;padding:28px;box-shadow:0 12px 24px rgba(0,0,0,.2);margin-bottom:20px}.grammar-card h2{color:#1a2a6c;margin-bottom:12px}.grammar-card p{line-height:1.55;color:#555;margin-bottom:14px}.sentence-row{display:flex;align-items:center;padding:10px 0;border-bottom:1px dashed #ddd;gap:10px}.sentence-row:last-child{border-bottom:none}.audio-btn{background:#e6f0ff;border:none;color:#2575fc;font-size:1.2rem;cursor:pointer;width:36px;height:36px;border-radius:50%}.english-text{font-weight:700;flex:1}.translation-text{color:#777;flex:1;font-style:italic}.quiz-question{background:#f8f9fa;border:1px solid #e7e7e7;border-radius:12px;padding:14px;margin-bottom:12px}.quiz-options label{display:block;margin-bottom:8px}.quiz-actions{display:flex;gap:10px}.quiz-btn{border:none;background:linear-gradient(to right,#1a2a6c,#2575fc);color:#fff;padding:10px 16px;border-radius:8px;font-weight:700;cursor:pointer}.quiz-btn-reset{border:1px solid #d0d0d0;background:#fff;padding:10px 16px;border-radius:8px;font-weight:700;cursor:pointer}.quiz-result{margin-top:12px;padding:10px;border-radius:8px;font-weight:700;display:none}.quiz-result.success{display:block;background:#eaf9ef;color:#1f7a3f}.quiz-result.warning{display:block;background:#fff5e6;color:#9a6200}h1{font-size:2.4rem;margin-bottom:8px;background:linear-gradient(to right,#fff,#ffd89b);-webkit-background-clip:text;background-clip:text;color:transparent}.subtitle{color:#fff}</style></head><body><div class="container"><header><a href="../../lesson'+lesson+'.html" class="back-btn"><i class="fas fa-arrow-left"></i> Voltar para Ingles '+lesson+'</a><h1>Grammar '+idx+'</h1><p class="subtitle">'+esc(topic)+'</p></header><div class="grammar-card"><h2><i class="fas fa-lightbulb"></i> Explicacao</h2><p>Nesta unidade voce aprende e pratica: <strong>'+esc(topic)+'</strong>.</p><p>Estude o padrao, ouca os exemplos e repita em voz alta para ganhar precisao e fluidez.</p></div><div class="grammar-card"><h2><i class="fas fa-volume-up"></i> Exemplos com Audio</h2>'+rows+'</div><div class="grammar-card"><h2><i class="fas fa-pen"></i> Mini Quiz da Unidade</h2>'+quizHtml+'<div class="quiz-actions"><button class="quiz-btn" id="check-quiz">Corrigir</button><button class="quiz-btn-reset" id="reset-quiz" type="button">Tentar novamente</button></div><div class="quiz-result" id="quiz-result"></div></div></div><script>for (const b of document.querySelectorAll(\'.audio-btn\')) b.onclick=()=>{const t=b.parentElement.querySelector(\'.english-text\').innerText; if(!(\'speechSynthesis\' in window)) return; speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang=\'en-US\'; u.rate=.9; speechSynthesis.speak(u);}; const answers='+JSON.stringify(quiz.map(q=>q.ans))+'; const result=document.getElementById(\'quiz-result\'); document.getElementById(\'check-quiz\').onclick=()=>{let points=0; for(let i=0;i<answers.length;i++){const c=document.querySelector(\'input[name="q\'+(i+1)+\'"]:checked\'); if(!c){result.className=\'quiz-result warning\'; result.textContent=\'Responda todas as questoes.\'; return;} if(Number(c.value)===answers[i]) points++;} result.className= points===answers.length ? \'quiz-result success\' : \'quiz-result warning\'; result.textContent= points===answers.length ? \'Excelente! \' + points + \'/\' + answers.length : \'Voce acertou \' + points + \'/\' + answers.length;}; document.getElementById(\'reset-quiz\').onclick=()=>{document.querySelectorAll(\'input[type=radio]:checked\').forEach(r=>r.checked=false); result.className=\'quiz-result\'; result.textContent=\'\';};</script></body></html>';
}

function vocabPage(lesson, idx, topic, items) {
  const cards = items.map((it) => '<article class="vocab-card"><h3>'+esc(it[0])+'</h3><p>'+esc(it[1])+'</p><img class="vocab-image" src="images/vocab'+idx+'/'+slugifyWord(it[0])+'.png" alt="'+esc(it[0])+'" onerror="this.onerror=null;this.src=\'https://via.placeholder.com/420x240/f2f4f8/1a2a6c?text=Vocabulary\';"><button class="audio-word" type="button" data-text="'+esc(it[0])+'"><i class="fas fa-volume-up"></i> Ouvir</button></article>').join('');
  const base = items.slice(0, 3);
  while (base.length < 3) base.push(['example', 'exemplo']);
  let q3 = {q:'Choose the correct translation for "'+base[2][0]+'".',opts:[base[0][1],base[2][1],base[1][1]],ans:1};
  if (/month/i.test(topic)) {
    q3 = {q:"Which month is Brazil's Independence Day?",opts:['September','June','December'],ans:0};
  } else if (/color/i.test(topic)) {
    q3 = {q:'What color do people commonly wear at a funeral?',opts:['Black','Pink','Orange'],ans:0};
  } else if (/clothes|accessories/i.test(topic)) {
    q3 = {q:'If it is cold, what is the best choice?',opts:['T-shirt and shorts','A jacket or coat','Flip-flops only'],ans:1};
  }
  const quiz = [
    {q:'How do you say "'+base[0][1]+'" in English?',opts:[base[1][0],base[0][0],base[2][0]],ans:1},
    {q:'What is the meaning of "'+base[1][0]+'" in Portuguese?',opts:[base[2][1],base[1][1],base[0][1]],ans:1},
    q3
  ];
  const quizHtml = quiz.map((q, i) => '<div class="quiz-question"><p>'+(i+1)+') '+esc(q.q)+'</p><div class="quiz-options">'+q.opts.map((o,j)=>'<label><input type="radio" name="q'+(i+1)+'" value="'+j+'"> '+esc(o)+'</label>').join('')+'</div></div>').join('');
  return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Ingles '+lesson+' - Vocabulario '+idx+'</title><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"><style>*{box-sizing:border-box;margin:0;padding:0;font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);min-height:100vh;padding:20px;color:#333}.container{max-width:1050px;margin:0 auto}.back-btn{display:inline-flex;gap:8px;align-items:center;text-decoration:none;color:white;background:rgba(255,255,255,0.2);padding:10px 18px;border-radius:999px;margin-bottom:20px}.card{background:rgba(255,255,255,.96);border-radius:18px;padding:28px;box-shadow:0 12px 24px rgba(0,0,0,.2)}h1{color:#b21f1f;margin-bottom:8px}.subtitle{color:#666;margin-bottom:18px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}.vocab-card{background:#fff;border:1px solid #eee;border-radius:12px;padding:12px}.vocab-card h3{color:#b21f1f;margin-bottom:5px;font-size:1.05rem}.vocab-card p{color:#666;margin-bottom:10px;font-size:0.95rem}.vocab-image{width:100%;height:120px;object-fit:cover;border:1px solid #eee;border-radius:10px;background:#fff;margin-bottom:10px}.audio-word{border:none;background:#1a2a6c;color:#fff;padding:8px 12px;border-radius:8px;cursor:pointer;font-weight:700}.quiz{margin-top:18px;background:#f8f9fa;border-radius:12px;padding:14px}.quiz-question{margin-bottom:10px}.quiz-options label{display:block;margin:5px 0}.quiz-btn{border:none;background:#008B8B;color:#fff;padding:10px 14px;border-radius:8px;font-weight:700;cursor:pointer}.quiz-result{margin-top:10px;font-weight:700}</style></head><body><div class="container"><a href="../../lesson'+lesson+'.html" class="back-btn"><i class="fas fa-arrow-left"></i> Voltar para Ingles '+lesson+'</a><div class="card"><h1>Vocabulario '+idx+'</h1><p class="subtitle">'+esc(topic)+' — todos os itens com audio.</p><div class="grid">'+cards+'</div><div class="quiz"><h3>Mini Quiz da Unidade</h3>'+quizHtml+'<button class="quiz-btn" id="check">Corrigir</button><div class="quiz-result" id="res"></div></div></div></div><script>for(const b of document.querySelectorAll(\'.audio-word\')){b.onclick=()=>{const t=b.getAttribute(\'data-text\'); if(!(\'speechSynthesis\' in window)) return; speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang=\'en-US\'; u.rate=.9; speechSynthesis.speak(u);};} const ans='+JSON.stringify(quiz.map(q=>q.ans))+'; document.getElementById(\'check\').onclick=()=>{let p=0; for(let i=0;i<ans.length;i++){const c=document.querySelector(\'input[name="q\'+(i+1)+\'"]:checked\'); if(!c){document.getElementById(\'res\').textContent=\'Responda todas as questoes.\'; return;} if(Number(c.value)===ans[i]) p++;} document.getElementById(\'res\').textContent=\'Resultado: \' + p + \'/\' + ans.length;};</script></body></html>';
}

function quizPage(lesson, title, qData, backName) {
  return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>'+esc(title)+'</title><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"><style>*{box-sizing:border-box;margin:0;padding:0;font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);min-height:100vh;padding:20px;color:#333;display:flex;align-items:center;justify-content:center}.container{width:100%;max-width:760px;background:rgba(255,255,255,.95);padding:34px;border-radius:18px;box-shadow:0 12px 24px rgba(0,0,0,.2);position:relative}.back-btn{position:absolute;top:16px;left:16px;color:#1a2a6c;text-decoration:none;font-weight:700}h1{text-align:center;color:#20B2AA;margin:10px 0 14px}.question-header{display:flex;justify-content:space-between;margin-bottom:18px;font-weight:700;color:#666;border-bottom:2px solid #eee;padding-bottom:8px}.question-text{font-size:1.2rem;font-weight:700;margin-bottom:16px;color:#1a2a6c}.option-btn{padding:12px;font-size:1rem;background:#f8f9fa;border:2px solid #ddd;border-radius:8px;cursor:pointer;display:block;width:100%;text-align:left;margin:8px 0}.option-btn.correct{background:#2E8B57;color:white;border-color:#2E8B57}.option-btn.wrong{background:#b21f1f;color:white;border-color:#b21f1f}.next-btn{display:none;width:100%;margin-top:16px;padding:12px;font-size:1rem;background:#20B2AA;color:white;border:none;border-radius:8px;cursor:pointer;font-weight:700}.result{display:none;text-align:center}.result h2{color:#1a2a6c;margin-bottom:10px}.result a{display:inline-block;margin-top:10px;padding:12px 22px;background:#1a2a6c;color:#fff;text-decoration:none;border-radius:8px;font-weight:700}</style></head><body><div class="container"><a href="../../lesson'+lesson+'.html" class="back-btn"><i class="fas fa-arrow-left"></i> Voltar</a><h1>'+esc(backName)+'</h1><div id="screen"><div class="question-header"><span id="qn">Pergunta 1 / '+qData.length+'</span><span id="qs">Pontos: 0</span></div><div class="question-text" id="qt"></div><div id="opts"></div><button class="next-btn" id="next">Proxima Pergunta</button></div><div id="result" class="result"><h2>Fim do Quiz!</h2><p>Pontuacao final: <strong id="final">0</strong> de '+qData.length+'</p><a href="../../lesson'+lesson+'.html">Voltar para Lesson '+lesson+'</a></div></div><script>const data='+JSON.stringify(qData)+'; let i=0,s=0,a=false; const qt=document.getElementById(\'qt\'),opts=document.getElementById(\'opts\'),qn=document.getElementById(\'qn\'),qs=document.getElementById(\'qs\'),next=document.getElementById(\'next\'); function load(){a=false; next.style.display=\'none\'; const d=data[i]; qn.textContent=\'Pergunta \' + (i+1) + \' / \' + data.length; qt.textContent=d.q; opts.innerHTML=\'\'; d.opts.forEach((o,idx)=>{const b=document.createElement(\'button\'); b.className=\'option-btn\'; b.textContent=o; b.onclick=()=>check(idx,b); opts.appendChild(b);}); } function check(idx,b){ if(a) return; a=true; const d=data[i]; const all=opts.querySelectorAll(\'.option-btn\'); if(idx===d.ans){b.classList.add(\'correct\'); s++; qs.textContent=\'Pontos: \' + s;} else {b.classList.add(\'wrong\'); all[d.ans].classList.add(\'correct\');} next.style.display=\'block\'; } next.onclick=()=>{ i++; if(i<data.length){ load(); } else { document.getElementById(\'screen\').style.display=\'none\'; document.getElementById(\'result\').style.display=\'block\'; document.getElementById(\'final\').textContent=s; }}; load();</script></body></html>';
}

function clozePage(lesson, plan) {
  const words = [];
  for (const topic of plan.vocab) {
    const list = vocabBank[topic] || [];
    if (list[0]) words.push(list[0][0].split(' ')[0]);
    if (list[1]) words.push(list[1][0].split(' ')[0]);
  }
  const q = words.slice(0, 20).map((w, i) => ({pre:(i+1)+'. Complete a frase com a palavra correta:',gap:w,post:'(contexto da lesson '+lesson+')'}));
  return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Fill in the Gaps - Lesson '+lesson+'</title><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css"><style>*{box-sizing:border-box;margin:0;padding:0;font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);min-height:100vh;padding:20px;color:#333}.container{max-width:900px;margin:0 auto;background:rgba(255,255,255,.95);padding:32px;border-radius:16px}.back-btn{display:inline-flex;gap:8px;align-items:center;color:#1a2a6c;text-decoration:none;font-weight:700;margin-bottom:14px}.question{background:#f8f9fa;padding:12px;border-left:5px solid #1a2a6c;border-radius:8px;margin:10px 0}.question input{margin:0 8px;padding:6px 8px;border:2px solid #ccc;border-radius:6px}.correct{border-color:#2E8B57!important;background:#e8f5e9}.incorrect{border-color:#b21f1f!important;background:#ffebee}.btn{margin-top:14px;border:none;background:#1a2a6c;color:#fff;padding:12px 16px;border-radius:8px;font-weight:700;cursor:pointer}.score{margin-top:10px;font-weight:700}</style></head><body><div class="container"><a href="../../lesson'+lesson+'.html" class="back-btn"><i class="fas fa-arrow-left"></i> Voltar para Lesson '+lesson+'</a><h1>Fill in the Gaps</h1><p>Pratique estruturas da lesson '+lesson+'.</p><div id="qs"></div><button class="btn" id="check">Verificar</button><div class="score" id="score"></div></div><script>const q='+JSON.stringify(q)+'; const c=document.getElementById(\'qs\'); q.forEach((x,i)=>{const d=document.createElement(\'div\'); d.className=\'question\'; d.innerHTML=\'<span>\'+x.pre+\'</span><input id="i\'+i+\'" data-a="\'+x.gap.toLowerCase()+\'"/><span>\'+x.post+\'</span>\'; c.appendChild(d);}); document.getElementById(\'check\').onclick=()=>{let p=0; q.forEach((x,i)=>{const inp=document.getElementById(\'i\'+i); const ok=inp.value.trim().toLowerCase()===inp.dataset.a; inp.classList.remove(\'correct\',\'incorrect\'); inp.classList.add(ok?\'correct\':\'incorrect\'); if(ok)p++;}); document.getElementById(\'score\').textContent=\'Pontuacao: \' + p + \' / \' + q.length;};</script></body></html>';
}

function matchPage(lesson, plan) {
  const pairs = [];
  let id = 1;
  for (const topic of plan.vocab) {
    const list = vocabBank[topic] || [];
    for (let i = 0; i < Math.min(3, list.length); i++) {
      pairs.push({id:id++,left:list[i][0],right:list[i][1]});
      if (pairs.length >= 20) break;
    }
    if (pairs.length >= 20) break;
  }
  while (pairs.length < 20) pairs.push({id:id,left:'topic '+id,right:'topico '+id++});
  return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Match the Pairs - Lesson '+lesson+'</title><style>*{box-sizing:border-box;margin:0;padding:0;font-family:Segoe UI,Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);padding:20px}.container{max-width:980px;margin:0 auto;background:rgba(255,255,255,.95);padding:30px;border-radius:16px}.columns{display:flex;gap:20px}.column{flex:1}.btn{display:block;width:100%;padding:10px;margin:6px 0;border:2px solid #ddd;border-radius:8px;background:#fff;cursor:pointer;text-align:left}.btn.sel{background:#1a2a6c;color:#fff;border-color:#1a2a6c}.btn.ok{background:#2E8B57;color:#fff;border-color:#2E8B57}.score{font-weight:700;margin:10px 0}.back{display:inline-block;margin-bottom:10px;color:#1a2a6c;text-decoration:none;font-weight:700}</style></head><body><div class="container"><a class="back" href="../../lesson'+lesson+'.html">Voltar para Lesson '+lesson+'</a><h1>Match the Pairs</h1><p class="score">Pares: <span id="m">0</span>/20</p><div class="columns"><div class="column" id="l"></div><div class="column" id="r"></div></div></div><script>const pairs='+JSON.stringify(pairs)+'; function sh(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;} const L=sh(pairs.slice()),R=sh(pairs.slice()); const l=document.getElementById(\'l\'),r=document.getElementById(\'r\'); let a=null,b=null,m=0; function pick(el,s){if(el.classList.contains(\'ok\')) return; if(s===\'l\'){if(a)a.classList.remove(\'sel\');a=el;a.classList.add(\'sel\');} else {if(b)b.classList.remove(\'sel\');b=el;b.classList.add(\'sel\');} if(a&&b){ if(a.dataset.id===b.dataset.id){a.classList.remove(\'sel\');b.classList.remove(\'sel\');a.classList.add(\'ok\');b.classList.add(\'ok\');m++;document.getElementById(\'m\').textContent=m;} else {const x=a,y=b; setTimeout(()=>{x.classList.remove(\'sel\');y.classList.remove(\'sel\');},300);} a=null;b=null;} } L.forEach(p=>{const x=document.createElement(\'button\');x.className=\'btn\';x.textContent=p.left;x.dataset.id=p.id;x.onclick=()=>pick(x,\'l\');l.appendChild(x);}); R.forEach(p=>{const x=document.createElement(\'button\');x.className=\'btn\';x.textContent=p.right;x.dataset.id=p.id;x.onclick=()=>pick(x,\'r\');r.appendChild(x);});</script></body></html>';
}

function dictationPage(lesson, plan) {
  const phrases = [];
  for (const topic of plan.vocab) {
    const list = vocabBank[topic] || [];
    for (const item of list.slice(0, 3)) phrases.push(item[0]);
  }
  const items = phrases.slice(0, 18);
  return `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Audio Dictation - Lesson ${lesson}</title><style>*{box-sizing:border-box;margin:0;padding:0;font-family:Segoe UI,Tahoma,Geneva,Verdana,sans-serif}body{background:linear-gradient(135deg,#1a2a6c,#b21f1f,#fdbb2d);padding:20px}.container{max-width:980px;margin:0 auto;background:rgba(255,255,255,.95);padding:30px;border-radius:16px}.row{display:grid;grid-template-columns:50px 130px 1fr;gap:10px;align-items:center;background:#f8f9fa;border-left:4px solid #20B2AA;padding:10px;border-radius:8px;margin:8px 0}.play{border:none;background:#1a2a6c;color:#fff;padding:8px;border-radius:8px;cursor:pointer}.inp{padding:8px;border:2px solid #ccc;border-radius:8px}.ok{border-color:#2E8B57!important;background:#e8f5e9}.bad{border-color:#b21f1f!important;background:#ffebee}.btn{margin-top:12px;border:none;background:#20B2AA;color:#fff;padding:10px 14px;border-radius:8px;font-weight:700}.back{display:inline-block;margin-bottom:10px;color:#1a2a6c;text-decoration:none;font-weight:700}</style></head><body><div class="container"><a class="back" href="../../lesson${lesson}.html">Voltar para Lesson ${lesson}</a><h1>Audio Dictation</h1><p>Ouca e escreva exatamente o que escutar.</p><div id="list"></div><button class="btn" id="check">Verificar</button><p id="score"></p></div><script>const items=${JSON.stringify(items)}; const list=document.getElementById('list'); items.forEach((t,i)=>{const d=document.createElement('div'); d.className='row'; const safe=t.replace(/"/g,'&quot;'); d.innerHTML='<strong>'+(i+1)+'.</strong><button class="play" data-t="'+safe+'">Ouvir</button><input class="inp" id="i'+i+'" data-a="'+t.toLowerCase().replace(/"/g,'')+'" placeholder="Digite o audio" />'; list.appendChild(d);}); document.querySelectorAll('.play').forEach(b=>{b.onclick=()=>{if(!('speechSynthesis' in window))return; speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(b.dataset.t); u.lang='en-US'; u.rate=.85; speechSynthesis.speak(u);};}); document.getElementById('check').onclick=()=>{let p=0; items.forEach((_,i)=>{const inp=document.getElementById('i'+i); const ok=inp.value.trim().toLowerCase()===inp.dataset.a; inp.classList.remove('ok','bad'); inp.classList.add(ok?'ok':'bad'); if(ok)p++;}); document.getElementById('score').textContent='Pontuacao: '+p+' / '+items.length;};</script></body></html>`;
}

function patchLessonPage(lesson) {
  const file = path.join(lessonsDir, 'lesson'+lesson+'.html');
  if (!fs.existsSync(file)) return;
  let c = fs.readFileSync(file, 'utf8');
  const newButtons = '<div class="game-buttons">\n                <a href="activities/lesson'+lesson+'/cloze'+lesson+'.html" class="btn-game btn-cloze">\n                    <i class="fas fa-edit"></i> Fill in the Gaps\n                </a>\n                <a href="activities/lesson'+lesson+'/match'+lesson+'.html" class="btn-game btn-match">\n                    <i class="fas fa-puzzle-piece"></i> Match the Pairs\n                </a>\n                <a href="activities/lesson'+lesson+'/quiz'+lesson+'.html" class="btn-game btn-quiz">\n                    <i class="fas fa-trophy"></i> Quiz da Unidade\n                </a>\n                <a href="activities/lesson'+lesson+'/dictation'+lesson+'.html" class="btn-game btn-dictation">\n                    <i class="fas fa-headphones"></i> Audio Dictation\n                </a>\n                <a href="activities/lesson'+lesson+'/final_quiz'+lesson+'.html" class="btn-game btn-quiz">\n                    <i class="fas fa-graduation-cap"></i> Final Quiz\n                </a>\n            </div>';
  c = c.replace(/<div class="game-buttons">[\s\S]*?<\/div>/, newButtons);
  fs.writeFileSync(file, c, 'utf8');
}

for (let lesson = 7; lesson <= 12; lesson++) {
  const plan = plans[lesson];
  const folder = path.join(lessonsDir, 'activities', 'lesson'+lesson);
  fs.mkdirSync(folder, { recursive: true });

  for (let i = 1; i <= 6; i++) {
    fs.writeFileSync(path.join(folder, 'grammar'+i+'.html'), grammarPage(lesson, i, plan.grammar[i-1]), 'utf8');
    const vocabItems = vocabBank[plan.vocab[i-1]] || [['key concept','conceito-chave'],['practice phrase','frase de pratica'],['example term','termo de exemplo'],['core expression','expressao central'],['high-frequency word','palavra frequente'],['context sentence','frase de contexto'],['useful collocation','colocacao util'],['review item','item de revisao']];
    fs.writeFileSync(path.join(folder, 'vocab'+i+'.html'), vocabPage(lesson, i, plan.vocab[i-1], vocabItems), 'utf8');
  }

  fs.writeFileSync(path.join(folder, 'cloze'+lesson+'.html'), clozePage(lesson, plan), 'utf8');
  fs.writeFileSync(path.join(folder, 'match'+lesson+'.html'), matchPage(lesson, plan), 'utf8');
  fs.writeFileSync(path.join(folder, 'dictation'+lesson+'.html'), dictationPage(lesson, plan), 'utf8');
  fs.writeFileSync(path.join(folder, 'quiz'+lesson+'.html'), quizPage(lesson, 'Quiz da Unidade - Lesson '+lesson, unitQuizData(lesson, plan), 'Quiz da Unidade'), 'utf8');
  fs.writeFileSync(path.join(folder, 'final_quiz'+lesson+'.html'), quizPage(lesson, 'Final Quiz - Lesson '+lesson, finalQuizData(lesson, plan), 'Final Quiz'), 'utf8');

  patchLessonPage(lesson);
}

console.log('Padronizacao concluida para lessons 7-12.');