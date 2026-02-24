#!/usr/bin/env python3
"""
Generate complete HTML activities for Lessons 3-12
Automatically creates 50 files: cloze3.html through final_quiz12.html
"""
import os
import json

OUTPUT_DIR = r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities"

def get_css(color1, color2):
    return f"""
body{{margin:0;padding:0;font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;background:linear-gradient(135deg,{color1},{color2});min-height:100vh;display:flex;justify-content:center;align-items:center}}
.container{{width:90%;max-width:900px;background:white;border-radius:15px;box-shadow:0 10px 40px rgba(0,0,0,0.2);overflow:hidden}}
.header{{background:linear-gradient(135deg,{color1},{color2});color:white;padding:30px;text-align:center}}
.header h1{{margin:0;font-size:2.5em;display:flex;align-items:center;justify-content:center;gap:15px}}
.header p{{margin:5px 0 0 0;font-size:1.1em;opacity:0.9}}
.content{{padding:40px}}
.instructions{{background:#f0f0f0;padding:15px;border-radius:8px;margin-bottom:20px}}
.instructions h3{{margin:0 0 10px 0;color:{color1}}}
.word-bank{{background:#f9f9f9;padding:15px;border-radius:8px;margin-bottom:20px}}
.word-bank h4{{margin:0 0 10px 0}}
.words{{display:flex;flex-wrap:wrap;gap:8px}}
.word-btn{{padding:8px 12px;background:#f0f0f0;border:2px solid {color1};color:{color1};border-radius:5px;cursor:pointer;font-weight:bold;transition:all 0.3s}}
.word-btn:hover{{background:{color1};color:white}}
.exercise{{margin:20px 0}}
.sentence{{background:#f9f9f9;padding:15px;margin:10px 0;border-radius:8px;line-height:1.8}}
.gap{{display:inline-block;position:relative}}
.gap-input{{padding:5px;border:2px solid #ccc;border-radius:4px;min-width:100px;font-family:monospace}}
.gap-input.correct{{background:#e8f5e9;border-color:#4caf50;color:#2e7d32}}
.gap-input.incorrect{{background:#ffebee;border-color:#f44336;color:#c62828}}
.question-block{{background:#f9f9f9;padding:15px;margin:15px 0;border-radius:8px}}
.question-text{{font-weight:bold;color:{color1};margin-bottom:10px}}
.options{{display:flex;flex-direction:column;gap:8px}}
.option{{display:flex;align-items:center;padding:10px;background:white;border-radius:5px;cursor:pointer;transition:all 0.3s}}
.option:hover{{background:#f0f0f0}}
.option input[type=radio]{{margin-right:10px;cursor:pointer}}
.option.correct{{background:#e8f5e9;border-left:4px solid #4caf50}}
.option.incorrect{{background:#ffebee;border-left:4px solid #f44336}}
.button-group{{display:flex;gap:10px;justify-content:center;margin-top:30px}}
.btn{{padding:12px 30px;border:none;border-radius:8px;font-size:1em;cursor:pointer;transition:all 0.3s;font-weight:bold}}
.btn-check{{background:linear-gradient(135deg,{color1},{color2});color:white}}
.btn-check:hover{{transform:translateY(-2px);box-shadow:0 5px 20px rgba(0,0,0,0.2)}}
.btn-back{{background:#f0f0f0;color:{color1};border:2px solid {color1}}}
.btn-back:hover{{background:{color1};color:white}}
.feedback{{margin-top:20px;padding:15px;border-radius:8px;background:#e3f2fd;color:#1565c0;text-align:center;font-weight:bold;display:none}}
.feedback.show{{display:block}}
.results{{margin-top:20px;padding:30px;border-radius:8px;background:linear-gradient(135deg,{color1},{color2});color:white;text-align:center;display:none}}
.results.show{{display:block}}
.score-value{{font-size:3em;font-weight:bold;margin:10px 0}}
@media(max-width:600px){{body{{padding:10px}}.header h1{{font-size:1.5em}}.content{{padding:20px}}.button-group{{flex-direction:column}}.btn{{width:100%}}}}
"""

# Lesson configurations
LESSONS = {
    3: {
        "theme": "Simple Present (he/she/it) + Jobs",
        "colors": ["#667eea", "#764ba2"],
        "qbank": ["works", "teaches", "helps", "drives", "designs", "codes", "manages", "cooks", "cares", "repairs", "sings", "fixes", "runs", "paints", "flies", "writes", "sells", "treats", "trains", "organizes"],
        "cloze_items": [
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
        ],
        "dictation_items": ["He works as an engineer.", "She teaches mathematics at school.", "The doctor helps patients every day.", "He drives a taxi in the city.", "She designs beautiful buildings.", "The programmer codes software.", "He manages a big company.", "She cooks delicious food.", "The nurse cares for patients.", "He repairs cars in the garage.", "She sings on the stage.", "The mechanic fixes broken machines.", "He runs a small business.", "She paints beautiful pictures.", "The pilot flies airplanes.", "He writes novels and books.", "She sells products to customers.", "The veterinarian treats animals.", "He trains employees at work.", "She organizes events."],
        "match_pairs": [
            ("Engineer", "Designs and builds structures"),
            ("Teacher", "Educates students in school"),
            ("Doctor", "Treats patients"),
            ("Taxi Driver", "Drives passengers"),
            ("Architect", "Plans buildings"),
            ("Programmer", "Writes code"),
            ("Manager", "Oversees operations"),
            ("Chef", "Cooks food"),
            ("Nurse", "Cares for patients"),
            ("Mechanic", "Fixes cars"),
            ("Singer", "Performs music"),
            ("Technician", "Repairs equipment"),
            ("Entrepreneur", "Runs businesses"),
            ("Artist", "Creates artwork"),
            ("Pilot", "Flies airplanes"),
            ("Writer", "Writes novels"),
            ("Salesperson", "Sells products"),
            ("Veterinarian", "Treats animals"),
            ("Trainer", "Teaches skills"),
            ("Organizer", "Plans events")
        ],
        "quiz_questions": [
            ("What does an engineer do?", ["Teaches students", "Designs and builds structures", "Cooks food"], 1),
            ("Where does a teacher work?", ["In a hospital", "In school", "In a garage"], 1),
            ("What is the job of a doctor?", ["Grows plants", "Treats patients", "Drives cars"], 1),
            ("Where does a taxi driver work?", ["In a factory", "In the city", "In a restaurant"], 1),
            ("What does an architect do?", ["Sings songs", "Plans buildings", "Flies airplanes"], 1),
            ("What does a programmer do?", ["Writes code", "Repairs cars", "Teaches classes"], 0),
            ("What is a manager responsible for?", ["Oversees operations", "Cooks food", "Fixes machines"], 0),
            ("Where does a chef work?", ["In a restaurant", "In a school", "In an office"], 0),
            ("What does a nurse do?", ["Operates machinery", "Cares for patients", "Sells products"], 1),
            ("What does a mechanic repair?", ["Computers", "Cars and machines", "Clothes"], 1),
            ("Where does a singer perform?", ["In a garage", "On stage", "In a hospital"], 1),
            ("What does a technician fix?", ["Electrical equipment", "Gardens", "Animals"], 0),
            ("What does an entrepreneur do?", ["Runs businesses", "Paints pictures", "Organizes events"], 0),
            ("What is an artist known for?", ["Creating paintings", "Flying planes", "Selling cars"], 0),
            ("What does a pilot do?", ["Treats patients", "Flies airplanes", "Teaches lessons"], 1),
            ("What does a writer create?", ["Buildings", "Novels and books", "Clothing"], 1),
            ("What does a salesperson do?", ["Fixes equipment", "Sells products", "Trains people"], 1),
            ("What is a veterinarian trained to do?", ["Treat animals", "Cook food", "Repair machines"], 0),
            ("What does a trainer do?", ["Teaches employees skills", "Designs buildings", "Performs music"], 0),
            ("What does an event organizer do?", ["Plans events", "Works with animals", "Writes code"], 0)
        ]
    },
    4: {
        "theme": "Superlative Adjectives + Descriptions",
        "colors": ["#f093fb", "#f5576c"],
        "qbank": ["tallest", "longest", "most expensive", "strongest", "worst", "smartest", "coldest", "fastest", "most beautiful", "cheapest", "brightest", "highest", "most interesting", "darkest", "smallest", "most modern", "hottest", "most talented", "best", "kindest"],
        "cloze_items": [
            ("This is the", "tallest", "building in the city"),
            ("She has the", "longest", "hair in her class"),
            ("This is the", "most expensive", "car I have seen"),
            ("He is the", "strongest", "person on the team"),
            ("That was the", "worst", "movie ever made"),
            ("She is the", "smartest", "student in school"),
            ("This is the", "coldest", "winter we had"),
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
        ],
        "dictation_items": ["This is the tallest building in the city.", "She has the longest hair in her class.", "This is the most expensive car I have ever seen.", "He is the strongest person on the team.", "That was the worst movie ever made.", "She is the smartest student in school.", "This is the coldest winter we have had.", "He has the fastest car in the neighborhood.", "That is the most beautiful sunset I have seen.", "This is the cheapest restaurant in town.", "She has the brightest smile in the office.", "This is the highest mountain in the world.", "That is the most interesting book I have read.", "He has the darkest eyes in his family.", "This is the smallest apartment I could find.", "She has the most modern house on the street.", "This is the hottest day of the year.", "He is the most talented musician I know.", "That is the best pizza restaurant in the city.", "She has the kindest soul I have ever met."],
        "match_pairs": [
            ("Building", "The tallest"),
            ("Hair", "The longest"),
            ("Car", "The most expensive"),
            ("Person", "The strongest"),
            ("Movie", "The worst"),
            ("Student", "The smartest"),
            ("Winter", "The coldest"),
            ("Speed", "The fastest"),
            ("Sunset", "The most beautiful"),
            ("Restaurant", "The cheapest"),
            ("Smile", "The brightest"),
            ("Mountain", "The highest"),
            ("Book", "The most interesting"),
            ("Eyes", "The darkest"),
            ("Apartment", "The smallest"),
            ("House", "The most modern"),
            ("Day", "The hottest"),
            ("Musician", "The most talented"),
            ("Pizza", "The best"),
            ("Soul", "The kindest")
        ],
        "quiz_questions": [
            ("Which superlative is correct?", ["the most tall", "the tallest", "the tallers"], 1),
            ("The shirt is ___ in the store.", ["the most cheap", "cheapest", "the cheapest"], 2),
            ("She has ___ eyes in the class.", ["the brightest", "the most bright", "brightest"], 0),
            ("What is ___?", ["A elephant", "the biggest animal", "the biggest of animals"], 1),
            ("This is ___ day of my life.", ["the most happy", "the happiest", "happiest"], 1),
            ("The mountain is ___.", ["the highest", "the most high", "higher"], 0),
            ("He lives ___ to school.", ["more nearest", "the nearest", "the most near"], 1),
            ("That is ___ idea.", ["the worst", "worsts", "the worthest"], 0),
            ("She wears ___ dress.", ["the most beautiful", "beautiflest", "the beautifulest"], 0),
            ("This is ___ restaurant in town.", ["better", "the best", "the goodest"], 1),
            ("He has ___ job.", ["the more interesting", "the interestingest", "the most interesting"], 2),
            ("That is ___ movie.", ["the longest", "the most long", "longests"], 0),
            ("She is ___ worker.", ["the fastest", "the quickest", "both A and B"], 2),
            ("This is ___ weather.", ["the coldest", "the most cold", "colders"], 0),
            ("He wears ___ shoes.", ["the expensive", "the most expensive", "expensivest"], 1),
            ("That is ___ building.", ["the biggest", "the most big", "bigest"], 0),
            ("This car is ___.", ["the slowest", "slowest", "the most slow"], 0),
            ("She has ___ smile.", ["kindest", "the kindest", "the most kind"], 1),
            ("What is ___?", ["the most impressive", "the impressivest", "more impressive"], 0),
            ("This is ___ answer.", ["the best", "the goodest", "the bettest"], 0)
        ]
    },
    5: {
        "theme": "Present Perfect vs Simple Past + Travel",
        "colors": ["#4facfe", "#00f2fe"],
        "qbank": ["have been", "has gone", "have visited", "has seen", "have traveled", "went", "saw", "visited", "traveled", "have lived", "lived", "have eaten", "ate", "have worked", "worked", "have studied", "studied", "have written", "wrote", "have discovered"],
        "cloze_items": [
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
        ],
        "dictation_items": ["I have been to Paris twice.", "She has gone to Brazil last month.", "We have visited many countries.", "He has seen that movie before.", "They have traveled around the world.", "I went to London in 2022.", "She saw the Eiffel Tower last year.", "We visited Japan two years ago.", "He traveled to Australia in January.", "They have lived in New York for five years.", "We lived in Berlin for three years.", "I have eaten sushi many times.", "She ate pizza yesterday.", "They have worked here since 2020.", "He worked at that company for two years.", "I have studied English for many years.", "She studied French in college.", "We have written three books together.", "He wrote a novel last year.", "They have discovered many places around the globe."],
        "match_pairs": [
            ("I have been", "Past action - specific time"),
            ("She has gone", "Present perfect - life experience"),
            ("We have visited", "Action at unspecified time"),
            ("He has seen", "Action relevant now"),
            ("They have traveled", "Present result matters"),
            ("I went", "Simple past - specific date"),
            ("She saw", "Finished action"),
            ("We visited", "Definite past time"),
            ("He traveled", "Specific period"),
            ("They have lived", "Duration from past to now"),
            ("We lived", "Past period ended"),
            ("I have eaten", "Multiple times"),
            ("She ate", "One specific time"),
            ("They have worked", "Start to present"),
            ("He worked", "Previous employment"),
            ("I have studied", "Long study period"),
            ("She studied", "Past education"),
            ("We have written", "Joint accomplishment"),
            ("He wrote", "Completed writing"),
            ("They have discovered", "Multiple discoveries")
        ],
        "quiz_questions": [
            ("I ___ to Paris three times.", ["went", "have been", "am going"], 1),
            ("She ___ her homework yesterday.", ["has done", "did", "does"], 1),
            ("They ___ in London since 2015.", ["lived", "have lived", "are living"], 1),
            ("He ___ the Iphone when it came out.", ["has bought", "bought", "buys"], 1),
            ("We ___ many places last summer.", ["have visited", "visited", "visit"], 1),
            ("I ___ English for 10 years.", ["studied", "have studied", "study"], 1),
            ("She ___ her job last month.", ["lost", "has lost", "loses"], 0),
            ("They ___ to the beach every weekend.", ["went", "have gone", "go"], 2),
            ("He ___ three books so far.", ["wrote", "has written", "writes"], 1),
            ("We ___ in this city for 5 years.", ["lived", "have lived", "live"], 1),
            ("I ___ sushi when I visited Japan.", ["ate", "have eaten", "eat"], 0),
            ("She ___ that new movie yet.", ["didn't see", "hasn't seen", "doesn't see"], 1),
            ("They ___ their house renovation last year.", ["finished", "have finished", "finish"], 0),
            ("He ___ me an email ten minutes ago.", ["has sent", "sent", "sends"], 1),
            ("We ___ each other since high school.", ["knew", "have known", "know"], 1),
            ("I ___ in this job for 8 years.", ["worked", "have worked", "work"], 1),
            ("She ___ to France many times.", ["went", "has gone", "goes"], 1),
            ("They ___ their first meeting in 2010.", ["had", "have had", "are having"], 0),
            ("He ___ his car yet.", ["didn't wash", "hasn't washed", "doesn't wash"], 1),
            ("We ___ at this restaurant before.", ["ate", "have eaten", "eat"], 1)
        ]
    },
    6: {
        "theme": "Second Conditional + Dreams/Plans",
        "colors": ["#f093fb", "#f5576c"],
        "qbank": ["would travel", "would live", "would buy", "would learn", "would work", "would become", "would start", "would visit", "would help", "would build", "would create", "would study", "would teach", "would run", "would open", "would write", "would paint", "would play", "would speak", "would make"],
        "cloze_items": [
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
        ],
        "dictation_items": ["If I had money, I would travel around the world.", "If she moved, she would live by the beach.", "If we won the lottery, we would buy a beautiful house.", "If he tried harder, he would learn Japanese.", "If they had more time, they would work on their hobby.", "If I studied harder, I would become a doctor.", "If he had capital, he would start his own business.", "If we had vacation, we would visit Italy.", "If they could help, they would assist more children.", "If I were rich, I would build schools.", "If she had talent, she would create art.", "If we had more time, we would study languages.", "If he was qualified, he would teach.", "If they had resources, they would run a charity.", "If I had a chance, I would open a restaurant.", "If she could dedicate time, she would write.", "If he had skills, he would paint masterpieces.", "If they practiced daily, they would play music.", "If I lived abroad, I would speak fluent English.", "If we had the chance, we would make a difference."],
        "match_pairs": [
            ("If I had money", "would travel"),
            ("If she moved", "would live"),
            ("If we won", "would buy"),
            ("If he tried", "would learn"),
            ("If they had time", "would work"),
            ("If I studied", "would become"),
            ("If he had capital", "would start"),
            ("If we had vacation", "would visit"),
            ("If they could", "would help"),
            ("If I were rich", "would build"),
            ("If she had talent", "would create"),
            ("If we had time", "would study"),
            ("If he was qualified", "would teach"),
            ("If they had resources", "would run"),
            ("If I had a chance", "would open"),
            ("If she could dedicate", "would write"),
            ("If he had skills", "would paint"),
            ("If they practiced", "would play"),
            ("If I lived abroad", "would speak"),
            ("If we had chance", "would make")
        ],
        "quiz_questions": [
            ("If I ___ you, I would accept.", ["was", "were", "am"], 1),
            ("If she ___ hard, she would pass.", ["studied", "study", "studies"], 0),
            ("If we ___ enough money, we would travel.", ["had", "have", "has"], 0),
            ("If he ___ the code, he could fix it.", ["knew", "know", "knows"], 0),
            ("If they ___ here, they would be happy.", ["lived", "live", "living"], 0),
            ("If I ___ famous, I would help others.", ["became", "become", "becomes"], 0),
            ("If she ___ the chance, she would try.", ["had", "have", "has"], 0),
            ("If we ___ to that country, what ___?", ["went", "would happen"], 0),
            ("If he ___ confident, he would speak up.", ["was", "were", "is"], 1),
            ("If they ___ time, they could help.", ["has", "had", "having"], 1),
            ("If I ___ to Paris, I would visit the Louvre.", ["went", "go", "goes"], 0),
            ("If she ___ rich, she would donate.", ["was", "were", "is"], 1),
            ("If we ___ the rules, we could join.", ["followed", "follow", "following"], 0),
            ("If he ___ the job, he would move.", ["got", "get", "gets"], 0),
            ("If they ___ us, we would go.", ["asked", "ask", "asking"], 0),
            ("If I ___ fluent, I would teach.", ["was", "were", "am"], 1),
            ("If she ___ the recipe, it would taste good.", ["followed", "follow", "following"], 0),
            ("If we ___ there, we could win.", ["competed", "compete", "competing"], 0),
            ("If he ___ interested, he would join.", ["was", "were", "is"], 1),
            ("If they ___ us support, we could do it.", ["gave", "give", "giving"], 0)
        ]
    },
    7: {
        "theme": "Third Conditional + Regrets",
        "colors": ["#fa709a", "#fee140"],
        "qbank": ["would have passed", "would have won", "would have succeeded", "would have been", "would have made", "would have studied", "would have traveled", "would have bought", "would have helped", "would have become", "would have started", "would have learned", "would have built", "would have created", "would have saved", "would have achieved", "would have avoided", "would have understood", "would have improved", "would have changed"],
        "cloze_items": [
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
        ],
        "dictation_items": ["If I had studied, I would have passed the exam.", "If she had trained, she would have won.", "If he had tried harder, he would have succeeded.", "If we had met earlier, it would have been wonderful.", "If they had chosen wisely, they would have made better decisions.", "If I had focused, I would have studied better.", "If she had saved money, she would have traveled to Europe.", "If we had saved, we would have bought a house.", "If they had asked, I would have helped them.", "If he had persisted, he would have become successful.", "If she had invested, she would have started a company.", "If we had listened, we would have learned from mistakes.", "If they had planned, they would have built something great.", "If I had been creative, I would have created art.", "If she had managed, she would have saved more money.", "If we had worked together, we would have achieved our dream.", "If he had been careful, he would have avoided trouble.", "If they had paid attention, they would have understood better.", "If I had practiced, I would have improved my skills.", "If she had made different choices, life would have changed for her."],
        "match_pairs": [
            ("If I had studied", "would have passed"),
            ("If she had trained", "would have won"),
            ("If he had tried", "would have succeeded"),
            ("If we had met", "would have been"),
            ("If they had chosen", "would have made"),
            ("If I had focused", "would have studied"),
            ("If she had saved", "would have traveled"),
            ("If we had saved", "would have bought"),
            ("If they had asked", "would have helped"),
            ("If he had persisted", "would have become"),
            ("If she had invested", "would have started"),
            ("If we had listened", "would have learned"),
            ("If they had planned", "would have built"),
            ("If I had been creative", "would have created"),
            ("If she had managed", "would have saved"),
            ("If we had worked", "would have achieved"),
            ("If he had been careful", "would have avoided"),
            ("If they had paid attention", "would have understood"),
            ("If I had practiced", "would have improved"),
            ("If she had chosen", "would have changed")
        ],
        "quiz_questions": [
            ("If they ___ the warning, they ___ accident.", ["ignored", "would have had"], 0),
            ("If he ___ harder, he ___ the race.", ["trained", "would have won"], 0),
            ("If we ___ support, we ___ it.", ["had", "could have done"], 0),
            ("If she ___ the job, she ___ rich.", ["taken", "would have been"], 0),
            ("If I ___ you, I ___ your offer.", ["heard", "would have accepted"], 0),
            ("If they ___ on time, they ___ missed.", ["arrived", "wouldn't have"], 0),
            ("If he ___ the instructions, he ___ it.", ["followed", "would have understood"], 0),
            ("If we ___ energy, we ___ finished.", ["had", "would have"], 0),
            ("If she ___ practice, she ___ better.", ["practiced", "would have been"], 0),
            ("If they ___ careful, they ___ problems.", ["been", "wouldn't have had"], 1),
            ("If I ___ earlier, I ___ on time.", ["left", "would have arrived"], 0),
            ("If he ___ invested, he ___ rich.", ["had", "would have become"], 0),
            ("If we ___ together, we ___ succeed.", ["worked", "would have"], 0),
            ("If she ___ her dream, she ___ happy.", ["pursued", "would have been"], 0),
            ("If they ___ the plan, they ___ won.", ["followed", "would have"], 0),
            ("If I ___ attention, I ___ it.", ["paid", "would have understood"], 0),
            ("If he ___ decision, he ___ regret.", ["made", "would have"], 0),
            ("If we ___ effort, we ___ achieved.", ["put", "would have"], 0),
            ("If she ___ confident, she ___ done it.", ["been", "would have"], 1),
            ("If they ___ support, they ___ failed.", ["had", "wouldn't have"], 0)
        ]
    },
    8: {
        "theme": "Present Perfect Continuous + Ongoing Actions",
        "colors": ["#a8edea", "#fed6e3"],
        "qbank": ["have been working", "has been studying", "have been living", "has been playing", "have been creating", "has been teaching", "have been running", "has been writing", "have been painting", "has been learning", "have been helping", "has been building", "have been traveling", "has been cooking", "have been dancing", "has been singing", "have been designing", "has been managing", "have been coding", "have been training"],
        "cloze_items": [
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
        ],
        "dictation_items": ["I have been working on this project for three months.", "She has been studying medicine for six years.", "We have been living in this city since 2020.", "He has been playing guitar for ten years.", "They have been creating art together for years.", "The teacher has been teaching here for five years.", "I have been running every morning for two months.", "She has been writing her novel for a year.", "He has been painting since he was young.", "We have been learning Spanish for six months.", "They have been helping the community for years.", "The team has been building this software for two years.", "I have been traveling around Europe for two weeks.", "She has been cooking professional meals for twenty years.", "He has been dancing professionally for fifteen years.", "We have been singing together in the choir for years.", "They have been designing fashion for decades.", "The manager has been managing this company for ten years.", "I have been coding websites since 2018.", "She has been training athletes for many years."],
        "match_pairs": [
            ("I have been working", "for 3 months"),
            ("She has been studying", "for 6 years"),
            ("We have been living", "since 2020"),
            ("He has been playing", "for 10 years"),
            ("They have been creating", "for years"),
            ("The teacher has been teaching", "for 5 years"),
            ("I have been running", "for 2 months"),
            ("She has been writing", "for a year"),
            ("He has been painting", "since young"),
            ("We have been learning", "for 6 months"),
            ("They have been helping", "for years"),
            ("The team has been building", "for 2 years"),
            ("I have been traveling", "for 2 weeks"),
            ("She has been cooking", "for 20 years"),
            ("He has been dancing", "for 15 years"),
            ("We have been singing", "for years"),
            ("They have been designing", "for decades"),
            ("The manager has been managing", "for 10 years"),
            ("I have been coding", "since 2018"),
            ("She has been training", "for many years")
        ],
        "quiz_questions": [
            ("I ___ Spanish for two years.", ["have been studying", "studied", "am studying"], 0),
            ("She ___ here since June.", ["is working", "has been working", "worked"], 1),
            ("They ___ in that house for 5 years.", ["have been living", "lived", "living"], 0),
            ("He ___ the guitar since he was 8.", ["has been playing", "played", "plays"], 0),
            ("We ___ for this goal for months.", ["have been working", "worked", "are working"], 0),
            ("The boss ___ the company for 20 years.", ["has been managing", "managed", "managing"], 0),
            ("I ___ in the gym five days a week.", ["have been going", "have gone", "go"], 0),
            ("She ___ her book since January.", ["has been writing", "wrote", "writes"], 0),
            ("They ___ in the rain all morning.", ["have been playing", "played", "play"], 0),
            ("He ___ the same job for 10 years.", ["has been doing", "did", "does"], 0),
            ("We ___ to find a solution.", ["have been trying", "tried", "try"], 0),
            ("The teacher ___ English for 15 years.", ["has been teaching", "taught", "teaches"], 0),
            ("I ___ this project since Monday.", ["have been working", "worked", "work"], 0),
            ("She ___ for the marathon for months.", ["has been training", "trained", "trains"], 0),
            ("They ___ to finish the building.", ["have been working", "worked", "work"], 0),
            ("He ___ in the music industry for years.", ["has been working", "worked", "works"], 0),
            ("We ___ to learn this language.", ["have been trying", "tried", "try"], 0),
            ("The company ___ this technology.", ["has been developing", "developed", "develops"], 0),
            ("I ___ my skills since I started.", ["have been improving", "improved", "improve"], 0),
            ("She ___ in that restaurant for 10 years.", ["has been working", "worked", "works"], 0)
        ]
    },
    9: {
        "theme": "Causative Verbs + Services",
        "colors": ["#ff9a56", "#ff6a88"],
        "qbank": ["have cut", "has repaired", "have cleaned", "has built", "have painted", "has designed", "have fixed", "has delivered", "have installed", "has remodeled", "have tailored", "has tuned", "have developed", "has edited", "have landscaped", "has translated", "have maintained", "has catered", "have renovated", "has styled"],
        "cloze_items": [
            ("I", "have cut", "my hair at the salon"),
            ("She", "has repaired", "her car at the mechanic"),
            ("We", "have cleaned", "our house by professionals"),
            ("He", "has built", "his house by a contractor"),
            ("They", "have painted", "their walls by artists"),
            ("She", "has designed", "her website by a developer"),
            ("I", "have fixed", "my computer by a technician"),
            ("We", "have delivered", "our furniture by movers"),
            ("He", "have installed", "solar panels by experts"),
            ("They", "has remodeled", "their kitchen by contractors"),
            ("I", "have tailored", "my dress by a seamstress"),
            ("She", "has tuned", "her piano by a professional"),
            ("We", "have developed", "our app by engineers"),
            ("He", "has edited", "his video by a professional"),
            ("They", "have landscaped", "their garden by experts"),
            ("I", "have translated", "my document by a translator"),
            ("She", "has maintained", "her garden by a gardener"),
            ("We", "has catered", "our event by a service"),
            ("He", "have renovated", "his house by contractors"),
            ("They", "has styled", "their interiors by a designer")
        ],
        "dictation_items": ["I have cut my hair at the salon.", "She has repaired her car at the mechanic.", "We have cleaned our house by professionals.", "He has built his house by a contractor.", "They have painted their walls by artists.", "She has designed her website by a developer.", "I have fixed my computer by a technician.", "We have delivered our furniture by movers.", "He has installed solar panels by experts.", "They have remodeled their kitchen by contractors.", "I have tailored my dress by a seamstress.", "She has tuned her piano by a professional.", "We have developed our app by engineers.", "He has edited his video by a professional.", "They have landscaped their garden by experts.", "I have translated my document by a translator.", "She has maintained her garden by a gardener.", "We have catered our event by a catering service.", "He has renovated his house by contractors.", "They have styled their interiors by a designer."],
        "match_pairs": [
            ("Hair", "cut at salon"),
            ("Car", "repaired by mechanic"),
            ("House", "cleaned by professionals"),
            ("Building", "built by contractor"),
            ("Walls", "painted by artists"),
            ("Website", "designed by developer"),
            ("Computer", "fixed by technician"),
            ("Furniture", "delivered by movers"),
            ("Solar panels", "installed by experts"),
            ("Kitchen", "remodeled by contractors"),
            ("Dress", "tailored by seamstress"),
            ("Piano", "tuned by professional"),
            ("App", "developed by engineers"),
            ("Video", "edited by professional"),
            ("Garden", "landscaped by experts"),
            ("Document", "translated by translator"),
            ("Lawn", "maintained by gardener"),
            ("Event", "catered by service"),
            ("House", "renovated by contractors"),
            ("Interior", "styled by designer")
        ],
        "quiz_questions": [
            ("I ___ my hair cut yesterday.", ["have", "had", "has"], 1),
            ("She ___ her car repaired last week.", ["has", "had", "have"], 1),
            ("We ___ our roof fixed last month.", ["have", "had", "has"], 1),
            ("He ___ his suit tailored for the event.", ["had", "have", "has"], 0),
            ("They ___ their house painted last summer.", ["had", "have", "has"], 0),
            ("I ___ my computer upgraded by a technician.", ["have", "had", "has"], 1),
            ("She ___ her wedding dress designed especially.", ["had", "have", "has"], 0),
            ("We ___ our new office renovated completely.", ["had", "have", "has"], 0),
            ("He ___ his shoes polished before the meeting.", ["had", "have", "has"], 0),
            ("They ___ their garden landscaped professionally.", ["had", "have", "has"], 0),
            ("I ___ my essay translated into English.", ["have", "had", "has"], 1),
            ("She ___ her website built by a professional.", ["had", "have", "has"], 0),
            ("We ___ our furniture delivered to our home.", ["had", "have", "has"], 0),
            ("He ___ his video edited by an expert.", ["had", "have", "has"], 0),
            ("They ___ their kitchen remodeled last year.", ["had", "have", "has"], 0),
            ("I ___ my photo restored by a specialist.", ["have", "had", "has"], 1),
            ("She ___ her car serviced regularly.", ["had", "have", "has"], 2),
            ("We ___ our child tutored in math.", ["have", "had", "has"], 0),
            ("He ___ his suit cleaned before wearing.", ["had", "have", "has"], 0),
            ("They ___ their event catered for 200 people.", ["had", "have", "has"], 0)
        ]
    },
    10: {
        "theme": "Inversion for Emphasis + Formal Expressions",
        "colors": ["#16213e", "#0f3460"],
        "qbank": ["Never have I", "Rarely do I", "Only then did I", "Seldom has she", "Not only did he", "In no way would I", "At no point have they", "Not once did I", "Under no circumstances would she", "Hardly ever do they", "Little did I know", "So impressed was I", "Such dedication had he", "Few people know", "Never again will I", "Scarcely had I", "Not until later did I", "Only after much effort", "In all my days have I", "By no means will they"],
        "cloze_items": [
            ("", "Never have I", "seen such beauty"),
            ("", "Rarely do I", "make mistakes"),
            ("", "Only then did I", "understand the truth"),
            ("", "Seldom has she", "been so happy"),
            ("", "Not only did he", "finish first, he was great"),
            ("", "In no way would I", "hurt anyone"),
            ("", "At no point have they", "failed us"),
            ("", "Not once did I", "complain"),
            ("", "Under no circumstances would she", "accept this"),
            ("", "Hardly ever do they", "visit anymore"),
            ("", "Little did I know", "what would happen"),
            ("", "So impressed was I", "with the performance"),
            ("", "Such dedication had he", "shown before"),
            ("", "Few people know", "the real truth"),
            ("", "Never again will I", "trust blindly"),
            ("", "Scarcely had I", "arrived when..."),
            ("", "Not until later did I", "realize the mistake"),
            ("", "Only after much effort", "did we succeed"),
            ("", "In all my days have I", "seen this wonder"),
            ("", "By no means will they", "surrender easily")
        ],
        "dictation_items": ["Never have I seen such beauty.", "Rarely do I make mistakes.", "Only then did I understand the truth.", "Seldom has she been so happy.", "Not only did he finish first, he was great.", "In no way would I hurt anyone.", "At no point have they failed us.", "Not once did I complain.", "Under no circumstances would she accept this offer.", "Hardly ever do they visit anymore.", "Little did I know what would happen.", "So impressed was I with the performance.", "Such dedication had he shown before.", "Few people know the real truth.", "Never again will I trust blindly.", "Scarcely had I arrived when it started.", "Not until later did I realize the mistake.", "Only after much effort did we succeed.", "In all my days have I seen this wonder.", "By no means will they surrender easily."],
        "match_pairs": [
            ("Never have I", "seen such beauty"),
            ("Rarely do I", "make mistakes"),
            ("Only then did I", "understand"),
            ("Seldom has she", "been so happy"),
            ("Not only did he", "finish first"),
            ("In no way would I", "hurt anyone"),
            ("At no point have they", "failed"),
            ("Not once did I", "complain"),
            ("Under no circumstances", "would she accept"),
            ("Hardly ever do they", "visit"),
            ("Little did I know", "what happened"),
            ("So impressed was I", "with performance"),
            ("Such dedication", "had he shown"),
            ("Few people", "know the truth"),
            ("Never again will I", "trust"),
            ("Scarcely had I", "arrived"),
            ("Not until later", "did I realize"),
            ("Only after effort", "did we succeed"),
            ("In all my days", "have I seen"),
            ("By no means", "will they surrender")
        ],
        "quiz_questions": [
            ("___ have I heard such a beautiful song.", ["Never", "Rarely", "Seldom"], 0),
            ("___ does he visit his family.", ["Hardly ever", "Never", "Seldom"], 0),
            ("___ had I realized my mistake.", ["Only after", "Not until later", "Scarcely"], 1),
            ("___ will I accept such behavior.", ["By no means", "In no way", "Never"], 2),
            ("___ was I with that show.", ["So impressed", "Much impressed", "Very impressed"], 0),
            ("___ did she understand the problem.", ["Only then", "Not until", "Later"], 0),
            ("___ did they fail the test.", ["Not once", "Never", "Hardly"], 0),
            ("___ has he complained about anything.", ["Seldom", "Rarely", "Never"], 0),
            ("___ would she agree to this deal.", ["Under no circumstances", "In no way", "Never"], 0),
            ("___ have they been so successful.", ["At no point", "Before", "Seldom"], 2),
            ("___ did people know about this secret.", ["Few", "Many", "All"], 0),
            ("___ will I make that mistake again.", ["Never again", "Again never", "Anymore"], 0),
            ("___ had I arrived when it rained.", ["Scarcely", "Just", "Only"], 0),
            ("___ did we accomplish our goal.", ["Only after", "At last", "Finally"], 0),
            ("___ have I witnessed in my life.", ["In all my days", "All my days", "Throughout my days"], 0),
            ("___ will those people surrender.", ["By no means", "In no way", "Never"], 0),
            ("___ was my amazement at the result.", ["So great", "Such", "Very"], 1),
            ("___ do they go to that place now.", ["Hardly ever", "Never", "Not often"], 0),
            ("___ could he perform at that level.", ["Little did I know", "Not only", "Such skill"], 2),
            ("___ did it take for us to succeed.", ["Only after much effort", "After much effort", "With much effort"], 0)
        ]
    },
    11: {
        "theme": "Alternatives to If + Conditions",
        "colors": ["#8ec5fc", "#e0c3fc"],
        "qbank": ["Unless", "Provided that", "As long as", "Supposing", "In case", "Given that", "On condition that", "So long as", "Granted that", "Should", "Were", "Had", "Could", "Whenever", "Whereas", "Otherwise", "If not", "If only", "Except that", "But if"],
        "cloze_items": [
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
        ],
        "dictation_items": ["Unless we leave now, we will be late.", "Provided that you work hard, you will succeed.", "As long as you follow rules, you are welcome.", "Supposing he comes, what will we do?", "In case of emergency, call 911.", "Given that you are experienced, take the job.", "On condition that you obey, I will help.", "So long as you stay safe, I do not worry.", "Granted that it is difficult, we must try.", "Should you need help, contact me.", "Were I in your position, I would accept.", "Had I known, I would have helped.", "Could you attend, it would help.", "Whenever you visit, call first.", "Whereas you promised, deliver now.", "Otherwise, we lose everything.", "If not today, then tomorrow.", "If only we had more time.", "Except that we have no money.", "But if we try, we might succeed."],
        "match_pairs": [
            ("Unless", "or we will be late"),
            ("Provided that", "you work hard"),
            ("As long as", "you follow rules"),
            ("Supposing", "he comes"),
            ("In case", "of emergency"),
            ("Given that", "you are experienced"),
            ("On condition that", "you obey"),
            ("So long as", "you are safe"),
            ("Granted that", "it is difficult"),
            ("Should", "you need help"),
            ("Were", "I in that position"),
            ("Had", "I known before"),
            ("Could", "you attend"),
            ("Whenever", "you visit"),
            ("Whereas", "you promised"),
            ("Otherwise", "we lose"),
            ("If not", "today"),
            ("If only", "we had time"),
            ("Except that", "we lack money"),
            ("But if", "we try hard")
        ],
        "quiz_questions": [
            ("___ you work hard, you will pass.", ["Unless", "Provided that", "As long as"], 1),
            ("___ we reach on time, we can start.", ["If not", "Unless", "Provided"], 0),
            ("You can stay ___ you obey the rules.", ["on condition that", "provided that", "so long as"], 0),
            ("___ you need anything, let me know.", ["Should", "If", "Were"], 0),
            ("___ I were you, I would accept.", ["Had", "Were", "If"], 1),
            ("___ I had known, things would be different.", ["Should", "Had", "Were"], 1),
            ("___ it rains tomorrow, we will reschedule.", ["Unless", "In case", "Provided that"], 1),
            ("___ he comes, what should we do?", ["Supposing", "Whereas", "As long as"], 0),
            ("I will help you, ___ you do your part.", ["on condition that", "unless", "if not"], 0),
            ("___ you come to the party, call first.", ["Whenever", "Unless", "Provided"], 0),
            ("We will lose everything ___ we act soon.", ["otherwise", "unless", "if not"], 0),
            ("___ that it is expensive, we should buy it.", ["Granted", "Given", "Provided"], 1),
            ("___ you have experience, apply for the job.", ["Given that", "In case", "Unless"], 0),
            ("___the system fails, activate backup mode.", ["Should", "If", "Were"], 0),
            ("I cannot help you ___ I have more information.", ["unless", "except that", "whereas"], 0),
            ("___ only we had known about this.", ["If", "Had", "Were"], 0),
            ("The plan would work ___ we have funding.", ["but if", "unless", "provided"], 0),
            ("___ we offer a discount, they will buy.", ["If only", "Were", "Unless"], 1),
            ("He promised to help ___ he actually did.", ["whereas", "except that", "but if"], 0),
            ("Success is guaranteed ___ you follow instructions exactly.", ["provided that", "unless", "as long as"], 0)
        ]
    },
    12: {
        "theme": "Subjunctive Mood + Formal Expressions",
        "colors": ["#c471ed", "#12c2e9"],
        "qbank": ["suggest that", "recommend that", "insist that", "demand that", "require that", "propose that", "advise that", "urge that", "implore that", "beg that", "stipulate that", "decree that", "wish that", "prefer that", "desire that", "request that", "ask that", "move that", "resolve that", "be vital that"],
        "cloze_items": [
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
        ],
        "dictation_items": ["I suggest that he take this job.", "We recommend that she study harder.", "They insist that he apologize immediately.", "The boss demands that we finish today.", "The law requires that everyone obey.", "I propose that we meet tomorrow.", "The teacher advises that you read more.", "We urge that you make a decision.", "She implores that he stays with her.", "I beg that you help me.", "The contract stipulates that payment be made.", "The king decrees that all obey.", "I wish that he were here.", "We prefer that you arrive early.", "They desire that she succeed.", "I request that you be quiet.", "He asks that we keep this secret.", "She moves that we adjourn.", "We resolve that we never quit.", "It is vital that we act now."],
        "match_pairs": [
            ("I suggest", "that he take"),
            ("We recommend", "that she study"),
            ("They insist", "that he apologize"),
            ("The boss demands", "that we finish"),
            ("The law requires", "that all obey"),
            ("I propose", "that we meet"),
            ("The teacher advises", "that you read"),
            ("We urge", "that you decide"),
            ("She implores", "that he stay"),
            ("I beg", "that you help"),
            ("The contract stipulates", "that payment be made"),
            ("The king decrees", "that all obey"),
            ("I wish", "that he were"),
            ("We prefer", "that you arrive"),
            ("They desire", "that she succeed"),
            ("I request", "that you be quiet"),
            ("He asks", "that we keep"),
            ("She moves", "that we adjourn"),
            ("We resolve", "that we value"),
            ("It is vital", "that we act")
        ],
        "quiz_questions": [
            ("I suggest that he ___ the job.", ["takes", "take", "took"], 1),
            ("We recommend that she ___ harder.", ["studies", "study", "studied"], 1),
            ("They insist that he ___.", ["apologizes", "apologize", "apologized"], 1),
            ("The boss demands that we ___ today.", ["finish", "finished", "finishes"], 0),
            ("The law requires that everyone ___.", ["obey", "obeys", "obeyed"], 0),
            ("I propose that we ___ tomorrow.", ["meet", "meets", "met"], 0),
            ("The teacher advises that you ___ more.", ["read", "reads", "reads"], 0),
            ("We urge that you ___ a decision.", ["make", "makes", "made"], 0),
            ("She implores that he ___ with her.", ["stay", "stays", "stayed"], 0),
            ("It is necessary that he ___ on time.", ["arrives", "arrive", "arrived"], 1),
            ("I wish that he ___ here.", ["is", "were", "was"], 1),
            ("We prefer that she ___ early.", ["arrive", "arrives", "arrived"], 0),
            ("They desire that she ___.", ["succeeds", "succeed", "succeeded"], 1),
            ("I request that you ___ quiet.", ["are", "be", "were"], 1),
            ("The law requires that all ___ obey.", ["citizens", "rules", None], 2),
            ("It is essential that we ___ now.", ["act", "acts", "acted"], 0),
            ("She asks that we ___ this secret.", ["keep", "keeps", "kept"], 0),
            ("He insists that she ___ him.", ["trust", "trusts", "trusted"], 0),
            ("It is important that they ___ on time.", ["arrive", "arrives", "arrived"], 0),
            ("The court orders that justice ___ served.", ["be", "is", "was"], 0)
        ]
    }
}

# Helper function to generate HTML for each activity type
def generate_cloze(lesson_num, theme, colors, qbank, cloze_items):
    css = get_css(colors[0], colors[1])
    sentences_html = ""
    for i, (subject, answer, rest) in enumerate(cloze_items, 1):
        sentences_html += f'<div class="sentence">{i}. {subject} <span class="gap"><input type="text" class="gap-input" data-answer="{answer}"></span> {rest}.</div>'
    
    body = f'''<div class="instructions">
        <h3><i class="fas fa-info-circle"></i> Instructions</h3>
        <p><strong>English:</strong> Complete the sentences with the correct word from the word bank.</p>
        <p><strong>Português:</strong> Complete as frases com a palavra correta.</p>
    </div>
    <div class="word-bank"><h4><i class="fas fa-list"></i> Word Bank</h4><div class="words" id="wordBank"></div></div>
    <form id="clozeForm"><div class="exercise">{sentences_html}</div>
        <div class="button-group">
            <button type="button" class="btn btn-check" onclick="checkAnswers()"><i class="fas fa-check"></i> Check</button>
            <button type="button" class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
        </div>
    </form>
    <div class="feedback" id="feedback"></div>'''
    
    script = f'''const words={json.dumps(qbank)};
    function initWordBank(){{const wb=document.getElementById('wordBank');words.forEach(w=>{{const btn=document.createElement('button');btn.type='button';btn.className='word-btn';btn.textContent=w;btn.onclick=(e)=>e.preventDefault();wb.appendChild(btn);}});}}
    function checkAnswers(){{const inputs=document.querySelectorAll('.gap-input');let correct=0;inputs.forEach(input=>{{const answer=input.getAttribute('data-answer').toLowerCase();const userAnswer=input.value.toLowerCase().trim();if(userAnswer===answer){{input.classList.add('correct');correct++}}else{{input.classList.add('incorrect')}}}});const feedback=document.getElementById('feedback');feedback.classList.add('show');const percentage=Math.round((correct/inputs.length)*100);feedback.innerHTML=`Score: ${{correct}}/${{inputs.length}}`;}}
    document.addEventListener('DOMContentLoaded',initWordBank);'''
    
    html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lesson {lesson_num} - Cloze</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<style>{css}</style></head><body>
<div class="container">
<div class="header"><h1><i class="fas fa-pen"></i> Lesson {lesson_num} - Cloze</h1><p>{theme}</p></div>
<div class="content">{body}</div></div>
<script>{script}</script></body></html>'''
    return html

def generate_dictation(lesson_num, theme, colors, dictation_items):
    css = get_css(colors[0], colors[1])
    
    body = f'''<div class="instructions">
        <h3><i class="fas fa-info-circle"></i> Instructions</h3>
        <p><strong>English:</strong> Listen to the sentence and type what you hear.</p>
    </div>
    <div class="dictation-box">
        <div id="currentSentence" style="font-size:1.2em;margin:20px 0;padding:20px;background:#f9f9f9;border-radius:8px;min-height:60px"></div>
        <button class="btn" onclick="speakSentence()"><i class="fas fa-microphone"></i> Play</button>
        <input type="text" id="dictationInput" placeholder="Type the sentence here..." style="width:100%;padding:10px;margin:20px 0;border:2px solid {colors[0]};border-radius:8px;font-size:1em">
        <div class="button-group">
            <button type="button" class="btn btn-check" onclick="checkDictation()"><i class="fas fa-check"></i> Check</button>
            <button type="button" class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
        </div>
    </div>
    <div class="results" id="results"></div>'''
    
    script = f'''const sentences={json.dumps(dictation_items)};let currentIdx=0;
    function speakSentence(){{const utterance=new SpeechSynthesisUtterance(sentences[currentIdx]);utterance.lang='en-US';utterance.rate=0.84;speechSynthesis.speak(utterance);}}
    function checkDictation(){{const input=document.getElementById('dictationInput').value.toLowerCase().trim();const correct=sentences[currentIdx].toLowerCase();if(input===correct){{currentIdx++;if(currentIdx<sentences.length){{document.getElementById('currentSentence').textContent=`${{currentIdx+1}}/20`;document.getElementById('dictationInput').value='';}}else{{showResults();}}}}else{{alert('Not exactly correct. Try again or click Next.')}}}}
    function showResults(){{document.querySelector('.dictation-box').style.display='none';document.getElementById('results').classList.add('show');document.getElementById('results').innerHTML=`<h2>Complete!</h2><p>You dictated 20 sentences!</p>`}}
    function nextSentence(){{currentIdx++;if(currentIdx<sentences.length){{document.getElementById('currentSentence').textContent=`${{currentIdx+1}}/20`;document.getElementById('dictationInput').value='';}}}}
    document.addEventListener('DOMContentLoaded',()=>{{document.getElementById('currentSentence').textContent='1/20';}});'''
    
    html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lesson {lesson_num} - Dictation</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<style>{css}</style></head><body>
<div class="container">
<div class="header"><h1><i class="fas fa-microphone"></i> Lesson {lesson_num} - Dictation</h1><p>{theme}</p></div>
<div class="content">{body}</div></div>
<script>{script}</script></body></html>'''
    return html

def generate_match(lesson_num, theme, colors, match_pairs):
    css = get_css(colors[0], colors[1])
    
    body = f'''<div class="instructions">
        <h3><i class="fas fa-info-circle"></i> Instructions</h3>
        <p><strong>English:</strong> Match the pairs by clicking on items.</p>
    </div>
    <div id="matchGrid" style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:20px 0"></div>
    <div class="button-group">
        <button type="button" class="btn" onclick="resetMatch()"><i class="fas fa-redo"></i> Reset</button>
        <button type="button" class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
    </div>
    <div class="results" id="results"></div>'''
    
    pairs_json = json.dumps(match_pairs)
    script = f'''const pairs={pairs_json};let selected=[];
    function renderMatch(){{const grid=document.getElementById('matchGrid');const allItems=[...pairs.map(p=>p[0]),...pairs.map(p=>p[1])].sort(()=>Math.random()-0.5);allItems.forEach((item,idx)=>{{const div=document.createElement('div');div.className='match-item';div.textContent=item;div.onclick=()=>selectItem(div,item);grid.appendChild(div);}});}}
    function selectItem(el,text){{if(el.classList.contains('matched'))return;if(selected.length===0){{selected.push({{el:el,text:text}});el.classList.add('selected');}}else{{selected.push({{el:el,text:text}});el.classList.add('selected');if(isMatch()){{selected.forEach(s=>s.el.classList.add('matched'));selected=[];checkComplete();}}else{{setTimeout(()=>{{selected.forEach(s=>s.el.classList.remove('selected'));selected=[];}},500)}}}}}}
    function isMatch(){{if(selected.length!==2)return false;const t1=selected[0].text,t2=selected[1].text;return pairs.some((p=>(p[0]===t1&&p[1]===t2)||(p[0]===t2&&p[1]===t1)));}}
    function checkComplete(){{const matched=document.querySelectorAll('.match-item.matched').length;if(matched===pairs.length*2){{document.getElementById('matchGrid').style.display='none';document.getElementById('results').classList.add('show');document.getElementById('results').innerHTML='<h2>Perfect!</h2><p>All pairs matched!</p>'}}}}
    function resetMatch(){{location.reload()}}
    document.addEventListener('DOMContentLoaded',renderMatch);'''
    
    match_css = css + f'''.match-item{{padding:20px;background:#f9f9f9;border:2px solid {colors[0]};border-radius:8px;cursor:pointer;text-align:center;font-weight:bold;transition:all 0.3s;}}
    .match-item:hover{{background:{colors[0]};color:white;}}
    .match-item.selected{{background:{colors[1]};color:white;transform:scale(1.05);}}
    .match-item.matched{{background:#4caf50;color:white;cursor:default;}}'''
    
    html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lesson {lesson_num} - Match</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<style>{match_css}</style></head><body>
<div class="container">
<div class="header"><h1><i class="fas fa-link"></i> Lesson {lesson_num} - Match</h1><p>{theme}</p></div>
<div class="content">{body}</div></div>
<script>{script}</script></body></html>'''
    return html

def generate_quiz(lesson_num, theme, colors, quiz_questions):
    css = get_css(colors[0], colors[1])
    
    body = f'''<div class="instructions">
        <h3><i class="fas fa-info-circle"></i> Instructions</h3>
        <p><strong>English:</strong> Choose the correct answer.</p>
    </div>
    <form id="quizForm"></form>
    <div class="button-group">
        <button class="btn btn-check" onclick="submitQuiz()"><i class="fas fa-check"></i> Submit</button>
        <button class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
    </div>
    <div class="results" id="results"></div>'''
    
    questions_json = json.dumps([{"q": q, "options": opts, "answer": ans} for q, opts, ans in quiz_questions])
    
    script = f'''const questions={questions_json};
    function renderQuiz(){{const form=document.getElementById('quizForm');questions.forEach((q,idx)=>{{const block=document.createElement('div');block.className='question-block';block.innerHTML=`<div class="question-text">${{idx+1}}. ${{q.q}}</div><div class="options">${{q.options.map((o,oi)=>`<label class="option"><input type="radio" name="q${{idx}}" value="${{oi}}"> ${{String.fromCharCode(97+oi)}}) ${{o}}</label>`).join('')}}</div>`;form.appendChild(block);}});}}
    function submitQuiz(){{let score=0;questions.forEach((q,idx)=>{{const sel=document.querySelector(`input[name="q${{idx}}"]:checked`);if(sel&&parseInt(sel.value)===q.answer){{score++;document.querySelector(`input[name="q${{idx}}"]`).closest('.option').classList.add('correct')}}else if(sel){{document.querySelector(`input[name="q${{idx}}"]:checked`).closest('.option').classList.add('incorrect');document.querySelector(`input[name="q${{idx}}"][value="${{q.answer}}"]`).closest('.option').classList.add('correct')}}}});const results=document.getElementById('results');results.classList.add('show');results.innerHTML=`<h2>Complete!</h2><div class="score-value">${{score}}/20</div><p>${{Math.round((score/20)*100)}}%</p>`;document.getElementById('quizForm').style.display='none'}}
    document.addEventListener('DOMContentLoaded',renderQuiz);'''
    
    html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lesson {lesson_num} - Quiz</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<style>{css}</style></head><body>
<div class="container">
<div class="header"><h1><i class="fas fa-question-circle"></i> Lesson {lesson_num} - Quiz</h1><p>{theme}</p></div>
<div class="content">{body}</div></div>
<script>{script}</script></body></html>'''
    return html

def generate_final_quiz(lesson_num, theme, colors, quiz_questions):
    css = get_css(colors[0], colors[1])
    
    body = f'''<div class="instructions">
        <h3><i class="fas fa-graduation-cap"></i> Final Assessment</h3>
        <p><strong>English:</strong> Complete this final quiz to assess your knowledge.</p>
    </div>
    <form id="finalForm"></form>
    <div class="button-group">
        <button class="btn btn-check" onclick="submitFinal()"><i class="fas fa-check"></i> Submit</button>
        <button class="btn btn-back" onclick="history.back()"><i class="fas fa-arrow-left"></i> Back</button>
    </div>
    <div class="results" id="results"></div>'''
    
    questions_json = json.dumps([{"q": q, "options": opts, "answer": ans} for q, opts, ans in quiz_questions])
    
    script = f'''const questions={questions_json};
    function renderFinal(){{const form=document.getElementById('finalForm');questions.forEach((q,idx)=>{{const block=document.createElement('div');block.className='question-block';block.innerHTML=`<div class="question-text">${{idx+1}}. ${{q.q}}</div><div class="options">${{q.options.map((o,oi)=>`<label class="option"><input type="radio" name="q${{idx}}" value="${{oi}}"> ${{String.fromCharCode(97+oi)}}) ${{o}}</label>`).join('')}}</div>`;form.appendChild(block);}});}}
    function getGrade(percent){{if(percent>=90)return'A+';if(percent>=85)return'A';if(percent>=75)return'B';if(percent>=65)return'C';if(percent>=50)return'D';return'F'}}
    function submitFinal(){{let score=0;questions.forEach((q,idx)=>{{const sel=document.querySelector(`input[name="q${{idx}}"]:checked`);if(sel&&parseInt(sel.value)===q.answer){{score++}}else if(sel){{document.querySelector(`input[name="q${{idx}}"]:checked`).closest('.option').classList.add('incorrect');document.querySelector(`input[name="q${{idx}}"][value="${{q.answer}}"]`).closest('.option').classList.add('correct')}}}});const percent=Math.round((score/20)*100);const grade=getGrade(percent);const results=document.getElementById('results');results.classList.add('show');results.innerHTML=`<h2>Final Results - Lesson {lesson_num}</h2><div class="score-value">${{score}}/20</div><div class="grade">${{percent}}% - Grade: <strong>${{grade}}</strong></div><p>${{grade==='A+'?'Excellent!':grade==='A'?'Great job!':grade==='B'?'Good work!':grade==='C'?'Satisfactory':'Please review'}}</p>`;document.getElementById('finalForm').style.display='none'}}
    document.addEventListener('DOMContentLoaded',renderFinal);'''
    
    match_css = css + f'''.grade{{font-size:1.5em;margin:15px 0;color:{colors[1]};font-weight:bold;}}'''
    
    html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lesson {lesson_num} - Final Quiz</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
<style>{match_css}</style></head><body>
<div class="container">
<div class="header"><h1><i class="fas fa-graduation-cap"></i> Lesson {lesson_num} - Final Quiz</h1><p>{theme}</p></div>
<div class="content">{body}</div></div>
<script>{script}</script></body></html>'''
    return html

# Generate ALL files
for lesson_num, data in LESSONS.items():
    lesson_dir = os.path.join(OUTPUT_DIR, f"lesson{lesson_num}")
    os.makedirs(lesson_dir, exist_ok=True)
    os.makedirs(os.path.join(lesson_dir, "images"), exist_ok=True)
    
    # Generate cloze
    cloze_html = generate_cloze(lesson_num, data["theme"], data["colors"], data["qbank"], data["cloze_items"])
    with open(os.path.join(lesson_dir, f"cloze{lesson_num}.html"), "w", encoding="utf-8") as f:
        f.write(cloze_html)
    
    # Generate dictation
    dictation_html = generate_dictation(lesson_num, data["theme"], data["colors"], data["dictation_items"])
    with open(os.path.join(lesson_dir, f"dictation{lesson_num}.html"), "w", encoding="utf-8") as f:
        f.write(dictation_html)
    
    # Generate match
    match_html = generate_match(lesson_num, data["theme"], data["colors"], data["match_pairs"])
    with open(os.path.join(lesson_dir, f"match{lesson_num}.html"), "w", encoding="utf-8") as f:
        f.write(match_html)
    
    # Generate quiz
    quiz_html = generate_quiz(lesson_num, data["theme"], data["colors"], data["quiz_questions"])
    with open(os.path.join(lesson_dir, f"quiz{lesson_num}.html"), "w", encoding="utf-8") as f:
        f.write(quiz_html)
    
    # Generate final_quiz
    final_html = generate_final_quiz(lesson_num, data["theme"], data["colors"], data["quiz_questions"])
    with open(os.path.join(lesson_dir, f"final_quiz{lesson_num}.html"), "w", encoding="utf-8") as f:
        f.write(final_html)
    
    print(f"✓ Lesson {lesson_num}: All 5 activities created")

print("\n✅ All 50 HTML files (10 lessons × 5 activities) generated successfully!")
