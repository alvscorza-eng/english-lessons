#!/usr/bin/env python3
"""Generate complete HTML activities for Lessons 3-12"""
import json

# Template structures
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>{css}</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><i class="{icon}"></i> {heading}</h1>
            <p>{theme}</p>
        </div>
        <div class="content">
            {body}
        </div>
    </div>
    <script>{script}</script>
</body>
</html>"""

BASE_CSS = """*{margin:0;padding:0;box-sizing:border-box}body{font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;background:linear-gradient(135deg,{color1} 0%,{color2} 100%);min-height:100vh;padding:20px}.container{max-width:900px;margin:0 auto;background:#fff;border-radius:15px;box-shadow:0 10px 40px rgba(0,0,0,0.2)}.header{background:linear-gradient(135deg,{color1} 0%,{color2} 100%);color:#fff;padding:30px;text-align:center}.content{padding:40px}.instructions{background:#f0f4ff;border-left:4px solid {color2};padding:20px;margin-bottom:30px;border-radius:5px}.instructions h3{color:{color2}}.word-bank{background:#fff3cd;padding:20px;margin-bottom:30px;border-radius:8px;border:2px solid #ffc107}.words{display:flex;flex-wrap:wrap;gap:10px}.word-btn{padding:8px 15px;background:#ffc107;border:none;border-radius:20px;cursor:pointer;font-weight:600;transition:all 0.3s}.word-btn:hover{background:#ffb300}.gap input{padding:8px 15px;border:2px solid {color2};border-radius:5px;min-width:120px;font-size:0.95em;margin:0 5px}.gap input.correct{border-color:#28a745;background:#f0fff4}.gap input.incorrect{border-color:#dc3545;background:#fff8f8}.sentence{font-size:1.08em;line-height:1.8;margin-bottom:15px;padding:15px;background:#f8f9fa;border-radius:8px}.btn-check{background:#28a745;color:#fff}.btn-back{background:{color2};color:#fff}.btn{padding:12px 30px;border:none;border-radius:8px;font-weight:600;cursor:pointer;transition:all 0.3s}.button-group{display:flex;gap:15px;margin-top:40px}.feedback{margin-top:20px;padding:15px;border-radius:8px;display:none}.feedback.show{display:block}.feedback.success{background:#d4edda;color:#155724;border:2px solid #28a745}.feedback.error{background:#f8d7da;color:#721c24;border:2px solid #dc3545}"""

# Lesson data
lessons_data = {
    3: {
        "theme": "Simple Present (he/she/it) + Jobs",
        "colors": ["#667eea", "#764ba2"],
        "content": {
            "words": ["works", "teaches", "helps", "drives", "designs", "codes", "manages", "cooks", "cares", "repairs", "sings", "fixes", "runs", "paints", "flies", "writes", "sells", "treats", "trains", "organizes"],
            "sentences": [
                ("He", "works", "as an engineer"),
                ("She", "teaches", "mathematics at school"),
                ("The doctor", "helps", "patients every day"),
                ("He", "drives", "a taxi in the city"),
                ("She", "designs", "beautiful buildings"),
                ("The programmer", "codes", "software"),
                ("He", "manages", "a big company"),
                ("She", "cooks", "delicious food"),
                ("The nurse", "cares", "for patients"),
                ("He", "repairs", "cars in the garage"),
                ("She", "sings", "on the stage"),
                ("The mechanic", "fixes", "broken machines"),
                ("He", "runs", "a small business"),
                ("She", "paints", "beautiful pictures"),
                ("The pilot", "flies", "airplanes"),
                ("He", "writes", "novels and books"),
                ("She", "sells", "products to customers"),
                ("The veterinarian", "treats", "animals"),
                ("He", "trains", "employees at work"),
                ("She", "organizes", "events")
            ]
        }
    },
    4: {
        "theme": "Superlative Adjectives + Descriptions",
        "colors": ["#f093fb", "#f5576c"],
        "content": {
            "words": ["tallest", "longest", "most expensive", "strongest", "worst", "smartest", "coldest", "fastest", "most beautiful", "cheapest", "brightest", "highest", "most interesting", "darkest", "smallest", "most modern", "hottest", "most talented", "best", "kindest"],
            "sentences": [
                ("This is the", "tallest", "building in the city"),
                ("She has the", "longest", "hair in her class"),
                ("This is the", "most expensive", "car I have ever seen"),
                ("He is the", "strongest", "person on the team"),
                ("That was the", "worst", "movie ever made"),
                ("She is the", "smartest", "student in the school"),
                ("This is the", "coldest", "winter we have had"),
                ("He has the", "fastest", "car in the area"),
                ("That is the", "most beautiful", "sunset I have seen"),
                ("This is the", "cheapest", "restaurant in town"),
                ("She has the", "brightest", "smile in the office"),
                ("This is the", "highest", "mountain in the world"),
                ("That is the", "most interesting", "book I have read"),
                ("He has the", "darkest", "eyes in his family"),
                ("This is the", "smallest", "apartment I found"),
                ("She has the", "most modern", "house on the street"),
                ("This is the", "hottest", "day of the year"),
                ("He is the", "most talented", "musician I know"),
                ("That is the", "best", "pizza restaurant"),
                ("She has the", "kindest", "soul I have met")
            ]
        }
    },
    5: {
        "theme": "Present Perfect vs Simple Past + Travel",
        "colors": ["#4facfe", "#00f2fe"],
        "content": {
            "words": ["have been", "has gone", "have visited", "has seen", "have traveled", "went", "saw", "visited", "traveled", "have lived", "lived", "have eaten", "ate", "have worked", "worked", "have studied", "studied", "have written", "wrote", "have discovered"],
            "sentences": [
                ("I", "have been", "to Paris twice"),
                ("She", "has gone", "to Brazil last month"),
                ("We", "have visited", "many countries"),
                ("He", "has seen", "that movie before"),
                ("They", "have traveled", "around the world"),
                ("I", "went", "to London in 2022"),
                ("She", "saw", "the Eiffel Tower last year"),
                ("We", "visited", "Japan two years ago"),
                ("He", "traveled", "to Australia in January"),
                ("They", "have lived", "in New York for 5 years"),
                ("We", "lived", "in Berlin for 3 years"),
                ("I", "have eaten", "sushi many times"),
                ("She", "ate", "pizza yesterday"),
                ("They", "have worked", "here since 2020"),
                ("He", "worked", "at that company for 2 years"),
                ("I", "have studied", "English for many years"),
                ("She", "studied", "French in college"),
                ("We", "have written", "three books together"),
                ("He", "wrote", "a novel last year"),
                ("They", "have discovered", "many places around the globe")
            ]
        }
    },
    6: {
        "theme": "Second Conditional + Dreams/Plans",
        "colors": ["#f093fb", "#f5576c"],
        "content": {
            "words": ["would travel", "would live", "would buy", "would learn", "would work", "would become", "would start", "would visit", "would help", "would build", "would create", "would study", "would teach", "would run", "would open", "would write", "would paint", "would play", "would speak", "would make"],
            "sentences": [
                ("If I had money, I", "would travel", "around the world"),
                ("If she moved, she", "would live", "by the beach"),
                ("If we won the lottery, we", "would buy", "a beautiful house"),
                ("If he tried, he", "would learn", "to speak Japanese"),
                ("If they had time, they", "would work", "on their hobby"),
                ("If I studied harder, I", "would become", "a doctor"),
                ("If he had capital, he", "would start", "his own business"),
                ("If we had vacation, we", "would visit", "Italy"),
                ("If they could, they", "would help", "more children"),
                ("If I were rich, I", "would build", "schools in poor areas"),
                ("If she had talent, she", "would create", "beautiful art"),
                ("If we had more time, we", "would study", "more languages"),
                ("If he was qualified, he", "would teach", "at the university"),
                ("If they had resources, they", "would run", "a charity"),
                ("If I had a chance, I", "would open", "a restaurant"),
                ("If she could dedicate time, she", "would write", "a novel"),
                ("If he had skills, he", "would paint", "masterpieces"),
                ("If they practiced daily, they", "would play", "professional music"),
                ("If I lived abroad, I", "would speak", "fluent English"),
                ("If we had the chance, we", "would make", "a difference")
            ]
        }
    },
    7: {
        "theme": "Third Conditional + Regrets",
        "colors": ["#fa709a", "#fee140"],
        "content": {
            "words": ["would have passed", "would have won", "would have succeeded", "would have been", "would have made", "would have studied", "would have traveled", "would have bought", "would have helped", "would have become", "would have started", "would have learned", "would have built", "would have created", "would have saved", "would have achieved", "would have avoided", "would have understood", "would have improved", "would have changed"],
            "sentences": [
                ("If I had studied, I", "would have passed", "the exam"),
                ("If she had trained, she", "would have won", "the competition"),
                ("If he had tried harder, he", "would have succeeded", "in his goal"),
                ("If we had met earlier, it", "would have been", "wonderful"),
                ("If they had chosen wisely, they", "would have made", "better decisions"),
                ("If I had focused, I", "would have studied", "better"),
                ("If she had saved money, she", "would have traveled", "to Europe"),
                ("If we had saved, we", "would have bought", "a house"),
                ("If they had asked, I", "would have helped", "them"),
                ("If he had persisted, he", "would have become", "successful"),
                ("If she had invested, she", "would have started", "a company"),
                ("If we had listened, we", "would have learned", "from mistakes"),
                ("If they had planned, they", "would have built", "something great"),
                ("If I had been creative, I", "would have created", "art"),
                ("If she had managed, she", "would have saved", "more money"),
                ("If we had worked together, we", "would have achieved", "our dream"),
                ("If he had been careful, he", "would have avoided", "trouble"),
                ("If they had paid attention, they", "would have understood", "better"),
                ("If I had practiced, I", "would have improved", "my skills"),
                ("If she had made different choices, life", "would have changed", "for her")
            ]
        }
    },
    8: {
        "theme": "Present Perfect Continuous + Ongoing Actions",
        "colors": ["#a8edea", "#fed6e3"],
        "content": {
            "words": ["have been working", "has been studying", "have been living", "has been playing", "have been creating", "has been teaching", "have been running", "has been writing", "have been painting", "has been learning", "have been helping", "has been building", "have been traveling", "has been cooking", "have been dancing", "has been singing", "have been designing", "has been managing", "have been coding", "have been training"],
            "sentences": [
                ("I", "have been working", "on this project for 3 months"),
                ("She", "has been studying", "medicine for 6 years"),
                ("We", "have been living", "in this city since 2020"),
                ("He", "has been playing", "guitar for 10 years"),
                ("They", "have been creating", "art together for years"),
                ("The teacher", "has been teaching", "here for 5 years"),
                ("I", "have been running", "every morning for 2 months"),
                ("She", "has been writing", "her novel for a year"),
                ("He", "has been painting", "since he was young"),
                ("We", "have been learning", "Spanish for 6 months"),
                ("They", "have been helping", "the community for years"),
                ("The team", "has been building", "this software for 2 years"),
                ("I", "have been traveling", "around Europe for 2 weeks"),
                ("She", "has been cooking", "professional meals for 20 years"),
                ("He", "has been dancing", "professionally for 15 years"),
                ("We", "have been singing", "together in the choir for years"),
                ("They", "have been designing", "fashion for decades"),
                ("The manager", "has been managing", "this company for 10 years"),
                ("I", "have been coding", "websites since 2018"),
                ("She", "has been training", "athletes for many years")
            ]
        }
    },
    9: {
        "theme": "Causative Verbs + Services",
        "colors": ["#ff9a56", "#ff6a88"],
        "content": {
            "words": ["have cut", "has repaired", "have cleaned", "has built", "have painted", "has designed", "have fixed", "has delivered", "have installed", "has remodeled", "have tailored", "has tuned", "have developed", "has edited", "have landscaped", "has translated", "have maintained", "has catered", "have renovated", "has styled"],
            "sentences": [
                ("I", "have cut", "my hair at the salon"),
                ("She", "has repaired", "her car at the mechanic"),
                ("We", "have cleaned", "our house by professionals"),
                ("He", "has built", "his house by a contractor"),
                ("They", "have painted", "their walls by artists"),
                ("She", "has designed", "her website by a developer"),
                ("I", "have fixed", "my computer by a technician"),
                ("We", "has delivered", "our furniture by movers"),
                ("He", "have installed", "solar panels by experts"),
                ("They", "has remodeled", "their kitchen by contractors"),
                ("I", "have tailored", "my dress by a seamstress"),
                ("She", "has tuned", "her piano by a professional"),
                ("We", "have developed", "our app by engineers"),
                ("He", "has edited", "his video by a professional"),
                ("They", "have landscaped", "their garden by experts"),
                ("I", "has translated", "my document by a translator"),
                ("She", "have maintained", "her garden by a gardener"),
                ("We", "has catered", "our event by a catering service"),
                ("He", "have renovated", "his house by contractors"),
                ("They", "has styled", "their interiors by a designer")
            ]
        }
    },
    10: {
        "theme": "Inversion for Emphasis + Formal Expressions",
        "colors": ["#16213e", "#0f3460"],
        "content": {
            "words": ["Never have I", "Rarely do I", "Only then did I", "Seldom has she", "Not only did he", "In no way would I", "At no point have they", "Not once did I", "Under no circumstances would she", "Hardly ever do they", "Little did I know", "So impressed was I", "Such dedication had he", "Few people know", "Never again will I", "Scarcely had I", "Not until later did I", "Only after much effort", "In all my days have I", "By no means will they"],
            "sentences": [
                ("", "Never have I", "seen such beauty"),
                ("", "Rarely do I", "make mistakes"),
                ("", "Only then did I", "understand the truth"),
                ("", "Seldom has she", "been so happy"),
                ("", "Not only did he", "finish first"),
                ("", "In no way would I", "hurt anyone"),
                ("", "At no point have they", "failed"),
                ("", "Not once did I", "complain"),
                ("", "Under no circumstances would she", "accept"),
                ("", "Hardly ever do they", "visit"),
                ("", "Little did I know", "what would happen"),
                ("", "So impressed was I", "with the performance"),
                ("", "Such dedication had he", "shown"),
                ("", "Few people know", "the truth"),
                ("", "Never again will I", "trust him"),
                ("", "Scarcely had I", "arrived when.."),
                ("", "Not until later did I", "realize"),
                ("", "Only after much effort", "did we succeed"),
                ("", "In all my days have I", "seen this"),
                ("", "By no means will they", "surrender")
            ]
        }
    },
    11: {
        "theme": "Alternatives to If + Conditions",
        "colors": ["#8ec5fc", "#e0c3fc"],
        "content": {
            "words": ["Unless", "Provided that", "As long as", "Supposing", "In case", "Given that", "On condition that", "So long as", "Granted that", "Should", "Were", "Had", "Could", "Whenever", "Whereas", "Otherwise", "If not", "If only", "Except that", "But if"],
            "sentences": [
                ("", "Unless", "we leave now, we will be late"),
                ("", "Provided that", "you work hard, you will succeed"),
                ("", "As long as", "you follow rules, you are welcome"),
                ("", "Supposing", "he comes, what will we do?"),
                ("", "In case", "of emergency, call 911"),
                ("", "Given that", "you are experienced, take the job"),
                ("", "On condition that", "you obey, I will help"),
                ("", "So long as", "you stay safe, I don't worry"),
                ("", "Granted that", "it's difficult, we must try"),
                ("", "Should", "you need help, contact me"),
                ("", "Were", "I in your position, I would accept"),
                ("", "Had", "I known, I would have helped"),
                ("", "Could", "you attend, it would help"),
                ("", "Whenever", "you visit, call first"),
                ("", "Whereas", "you promised, deliver now"),
                ("", "Otherwise", "we lose everything"),
                ("", "If not", "today, then tomorrow"),
                ("", "If only", "we had more time"),
                ("", "Except that", "we have no money"),
                ("", "But if", "we try, we might succeed")
            ]
        }
    },
    12: {
        "theme": "Subjunctive Mood + Formal Expressions",
        "colors": ["#c471ed", "#12c2e9"],
        "content": {
            "words": ["suggest that", "recommend that", "insist that", "demand that", "require that", "propose that", "advise that", "urge that", "implore that", "beg that", "stipulate that", "decree that", "wish that", "prefer that", "desire that", "request that", "ask that", "move that", "resolve that", "be vital that"],
            "sentences": [
                ("I", "suggest that", "he take this job"),
                ("We", "recommend that", "she study harder"),
                ("They", "insist that", "he apologize"),
                ("The boss", "demand that", "we finish today"),
                ("The law", "require that", "everyone obey"),
                ("I", "propose that", "we meet tomorrow"),
                ("The teacher", "advise that", "you read more"),
                ("We", "urge that", "you make a decision"),
                ("She", "implore that", "he stays"),
                ("I", "beg that", "you help me"),
                ("The contract", "stipulate that", "payment be made"),
                ("The king", "decree that", "all obey"),
                ("I", "wish that", "he were here"),
                ("We", "prefer that", "you arrive early"),
                ("They", "desire that", "she succeed"),
                ("I", "request that", "you be quiet"),
                ("He", "ask that", "we keep secret"),
                ("She", "move that", "we adjourn"),
                ("We", "resolve that", "we never quit"),
                ("It's", "be vital that", "we act now")
            ]
        }
    }
}

def generate_cloze_html(lesson_num, theme, colors, content):
    """Generate cloze activity HTML"""
    css = BASE_CSS.format(color1=colors[0], color2=colors[1])
    
    sentences_html = ""
    for i, (subject, answer, rest) in enumerate(content["sentences"], 1):
        sentences_html += f'''<div class="sentence">{i}. {subject} <span class="gap"><input type="text" class="gap-input" data-answer="{answer}" data-number="{i}"></span> {rest}.</div>'''
    
    body = f"""<div class="instructions">
        <h3><i class="fas fa-info-circle"></i> Instructions</h3>
        <p><strong>English:</strong> Complete the sentences with the correct word from the word bank.</p>
        <p><strong>Português:</strong> Complete as frases com a palavra correta do banco de palavras.</p>
    </div>
    <div class="word-bank">
        <h4><i class="fas fa-list"></i> Word Bank</h4>
        <div class="words" id="wordBank"></div>
    </div>
    <form id="clozeForm">
        <div class="exercise">
            {sentences_html}
        </div>
        <div class="button-group">
            <button type="button" class="btn btn-check" onclick="checkAnswers()"><i class="fas fa-check"></i> Check</button>
            <button type="button" class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
        </div>
    </form>
    <div class="feedback" id="feedback"></div>"""
    
    script = f"""const words={json.dumps(content['words'])};function initWordBank(){{const wb=document.getElementById('wordBank');words.forEach(w=>{{const btn=document.createElement('button');btn.type='button';btn.className='word-btn';btn.textContent=w;btn.onclick=(e)=>e.preventDefault();wb.appendChild(btn);}});}}function checkAnswers(){{const inputs=document.querySelectorAll('.gap-input');let correct=0;inputs.forEach(input=>{{const answer=input.getAttribute('data-answer').toLowerCase();const userAnswer=input.value.toLowerCase().trim();if(userAnswer===answer){{input.classList.add('correct');correct++}}else{{input.classList.add('incorrect')}}}});const feedback=document.getElementById('feedback');feedback.classList.add('show');const percentage=Math.round((correct/inputs.length)*100);feedback.innerHTML=`<i class="fas fa-${{percentage===100?'check-circle':'times-circle'}}"></i> Score: ${{correct}}/${{inputs.length}}`;}}document.addEventListener('DOMContentLoaded',initWordBank);"""
    
    return HTML_TEMPLATE.format(
        title=f"Lesson {lesson_num} - Cloze",
        css=css,
        icon="fas fa-pen",
        heading=f"Lesson {lesson_num} - Cloze",
        theme=theme,
        body=body,
        script=script
    )

# Generate all lessons
all_lessons = []
for lesson_num in range(3, 13):
    data = lessons_data[lesson_num]
    lesson_obj = {
        "lesson": lesson_num,
        "theme": data["theme"],
        "activities": {
            "cloze": generate_cloze_html(lesson_num, data["theme"], data["colors"], data["content"]),
            "dictation": f"<!-- Dictation for Lesson {lesson_num} -->",
            "match": f"<!-- Match for Lesson {lesson_num} -->",
            "quiz": f"<!-- Quiz for Lesson {lesson_num} -->",
            "final_quiz": f"<!-- Final Quiz for Lesson {lesson_num} -->"
        }
    }
    all_lessons.append(lesson_obj)

# Output complete JSON
output = {"lessons": all_lessons}
with open("c:\\Users\\User\\Desktop\\English Study\\EnglishHub\\all_lessons_complete.json", "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print("✓ Generated complete JSON with all lesson cloze activities")
print(f"✓ Total lessons: {len(all_lessons)}")
print(f"✓ File saved to: all_lessons_complete.json")
