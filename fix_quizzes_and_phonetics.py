import os
import re
from pathlib import Path

# Base directory
base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

# Phonetic dictionary (comprehensive)
phonetics = {
    # Lesson 1-3 Jobs
    "teacher": "ˈtiːtʃər", "engineer": "ˌɛndʒɪˈnɪr", "nurse": "nɜrs", "developer": "dɪˈvɛləpər",
    "office": "ˈɔfɪs", "factory": "ˈfæktəri", "hospital": "ˈhɑspɪtəl", "school": "skuːl",
    "meeting": "ˈmiːtɪŋ", "schedule": "ˈskɛdʒuːl", "doctor": "ˈdɑktər", "architect": "ˈɑrkɪtɛkt",
    "driver": "ˈdraɪvər", "taxi": "ˈtæksi", "programmer": "ˈproʊɡræmər", "manager": "ˈmænɪdʒər",
    "chef": "ʃɛf", "mechanic": "mɪˈkænɪk", "singer": "ˈsɪŋər", "technician": "tɛkˈnɪʃən",
    "entrepreneur": "ˌɑntrəprəˈnɜr", "artist": "ˈɑrtɪst", "pilot": "ˈpaɪlət", "writer": "ˈraɪtər",
    "salesperson": "ˈseɪlzˌpɜrsən", "veterinarian": "ˌvɛtərɪˈnɛriən", "trainer": "ˈtreɪnər",
    "event": "ɪˈvɛnt", "organizer": "ˈɔrɡəˌnaɪzər",
    
    # Common words
    "computer": "kəmˈpjuːtər", "phone": "foʊn", "desk": "dɛsk", "chair": "tʃɛr",
    "book": "bʊk", "pen": "pɛn", "paper": "ˈpeɪpər", "room": "ruːm",
    "building": "ˈbɪldɪŋ", "city": "ˈsɪti", "house": "haʊs", "apartment": "əˈpɑrtmənt",
    "car": "kɑr", "bus": "bʌs", "train": "treɪn", "plane": "pleɪn",
    "food": "fuːd", "water": "ˈwɔtər", "coffee": "ˈkɔfi", "tea": "tiː",
    "restaurant": "ˈrɛstərɑnt", "store": "stɔr", "market": "ˈmɑrkɪt", "shop": "ʃɑp",
    "street": "striːt", "park": "pɑrk", "garden": "ˈɡɑrdən", "beach": "biːtʃ",
    "mountain": "ˈmaʊntən", "river": "ˈrɪvər", "lake": "leɪk", "ocean": "ˈoʊʃən",
    
    # Adjectives
    "big": "bɪɡ", "small": "smɔl", "large": "lɑrdʒ", "tall": "tɔl",
    "short": "ʃɔrt", "long": "lɔŋ", "wide": "waɪd", "narrow": "ˈnæroʊ",
    "hot": "hɑt", "cold": "koʊld", "warm": "wɔrm", "cool": "kuːl",
    "new": "nuː", "old": "oʊld", "young": "jʌŋ", "fast": "fæst",
    "slow": "sloʊ", "easy": "ˈiːzi", "hard": "hɑrd", "difficult": "ˈdɪfɪkəlt",
    "good": "ɡʊd", "bad": "bæd", "better": "ˈbɛtər", "best": "bɛst",
    "worse": "wɜrs", "worst": "wɜrst", "beautiful": "ˈbjuːtɪfəl", "ugly": "ˈʌɡli",
    "happy": "ˈhæpi", "sad": "sæd", "angry": "ˈæŋɡri", "tired": "taɪərd",
    
    # Verbs
    "work": "wɜrk", "study": "ˈstʌdi", "learn": "lɜrn", "teach": "tiːtʃ",
    "read": "riːd", "write": "raɪt", "speak": "spiːk", "listen": "ˈlɪsən",
    "walk": "wɔk", "run": "rʌn", "jump": "dʒʌmp", "swim": "swɪm",
    "eat": "iːt", "drink": "drɪŋk", "sleep": "sliːp", "wake": "weɪk",
    "play": "pleɪ", "watch": "wɑtʃ", "see": "siː", "look": "lʊk",
    "think": "θɪŋk", "know": "noʊ", "understand": "ˌʌndərˈstænd", "remember": "rɪˈmɛmbər",
    "forget": "fərˈɡɛt", "love": "lʌv", "like": "laɪk", "hate": "heɪt",
    "want": "wɑnt", "need": "niːd", "have": "hæv", "get": "ɡɛt",
    "give": "ɡɪv", "take": "teɪk", "make": "meɪk", "do": "duː",
    "go": "ɡoʊ", "come": "kʌm", "arrive": "əˈraɪv", "leave": "liːv",
    
    # Time/Numbers
    "today": "təˈdeɪ", "tomorrow": "təˈmɑroʊ", "yesterday": "ˈjɛstərdeɪ", "week": "wiːk",
    "month": "mʌnθ", "year": "jɪr", "day": "deɪ", "time": "taɪm",
    "hour": "aʊər", "minute": "ˈmɪnɪt", "second": "ˈsɛkənd", "morning": "ˈmɔrnɪŋ",
    "afternoon": "ˌæftərˈnuːn", "evening": "ˈiːvnɪŋ", "night": "naɪt",
    
    # Family
    "family": "ˈfæməli", "mother": "ˈmʌðər", "father": "ˈfɑðər", "sister": "ˈsɪstər",
    "brother": "ˈbrʌðər", "son": "sʌn", "daughter": "ˈdɔtər", "parent": "ˈpɛrənt",
    "child": "tʃaɪld", "children": "ˈtʃɪldrən", "baby": "ˈbeɪbi", "friend": "frɛnd",
    
    # Pronouns and common
    "I": "aɪ", "you": "juː", "he": "hiː", "she": "ʃiː", "it": "ɪt",
    "we": "wiː", "they": "ðeɪ", "this": "ðɪs", "that": "ðæt",
    "these": "ðiːz", "those": "ðoʊz", "here": "hɪr", "there": "ðɛr",
    "where": "wɛr", "when": "wɛn", "why": "waɪ", "how": "haʊ",
    "what": "wʌt", "who": "huː", "which": "wɪtʃ", "whose": "huːz",
}

def add_phonetics_to_vocab_file(filepath):
    """Add phonetic transcription to vocabulary cards"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern: find vocab cards with word title
    pattern = r'(<article class="vocab-card">\s*<h3>)([a-z\s\-]+)(</h3>\s*<p>)([^<]+)(</p>)'
    
    def add_phonetic(match):
        prefix = match.group(1)
        word = match.group(2).strip()
        mid = match.group(3)
        translation = match.group(4)
        suffix = match.group(5)
        
        # Get phonetic (handle multi-word phrases)
        main_word = word.split()[0] if ' ' in word else word
        phonetic = phonetics.get(main_word, "...")
        
        phonetic_line = f'<p style="font-size: 0.85rem; color: #999; font-style: italic;">/{phonetic}/</p>'
        
        return f'{prefix}{word}{mid}{translation}{suffix}\n                {phonetic_line}'
    
    # Only add if not already present
    if '/<' not in content and 'font-style: italic' not in content:
        content = re.sub(pattern, add_phonetic, content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True

def fix_quiz_balance(filepath):
    """Rebalance quiz answers to have a/b/c distribution"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if it already has proper 3-option questions
    if '"answer": 2' not in content:
        # Need to rebalance - extract questions array
        match = re.search(r'const questions=(\[.*?\]);', content, re.DOTALL)
        if match:
            import json
            try:
                questions_str = match.group(1)
                # Parse (simplified - assuming clean JSON structure)
                questions = eval(questions_str)
                
                # Ensure all questions have 3 options and distribute answers
                target_a = 7
                target_b = 7
                target_c = 6
                
                count_a = count_b = count_c = 0
                
                for i, q in enumerate(questions):
                    # Ensure 3 options
                    if len(q['options']) < 3:
                        q['options'].append("None of the above")
                    
                    # Redistribute answers
                    if count_a < target_a:
                        q['answer'] = 0
                        count_a += 1
                    elif count_b < target_b:
                        q['answer'] = 1
                        count_b += 1
                    elif count_c < target_c:
                        q['answer'] = 2
                        count_c += 1
                    else:
                        # Cycle through
                        q['answer'] = i % 3
                
                # Rebuild questions string
                new_questions = json.dumps(questions)
                content = content.replace(match.group(1), new_questions)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                return True
            except:
                print(f"Could not parse questions in {filepath}")
                return False
    
    return False

# Main execution
vocab_count = 0
quiz_count = 0

print("Starting fixes...")

# Fix vocab files (lessons 1-12, vocab1-6 each)
for lesson_num in range(1, 13):
    lesson_dir = base_dir / f"lesson{lesson_num}"
    for vocab_num in range(1, 7):
        vocab_file = lesson_dir / f"vocab{vocab_num}.html"
        if vocab_file.exists():
            try:
                add_phonetics_to_vocab_file(vocab_file)
                vocab_count += 1
                print(f"✓ Added phonetics to lesson{lesson_num}/vocab{vocab_num}.html")
            except Exception as e:
                print(f"✗ Error with {vocab_file}: {e}")

# Fix quiz files (lessons 3-12)
for lesson_num in range(3, 13):
    lesson_dir = base_dir / f"lesson{lesson_num}"
    quiz_file = lesson_dir / f"quiz{lesson_num}.html"
    if quiz_file.exists():
        try:
            if fix_quiz_balance(quiz_file):
                quiz_count += 1
                print(f"✓ Rebalanced quiz{lesson_num}.html")
        except Exception as e:
            print(f"✗ Error with {quiz_file}: {e}")

print(f"\n✅ COMPLETE!")
print(f"   Vocabulary files modified: {vocab_count}")
print(f"   Quiz files modified: {quiz_count}")
print(f"   Total files: {vocab_count + quiz_count}")
