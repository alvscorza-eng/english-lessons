import os
import re
from pathlib import Path

base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

# Extended comprehensive phonetic dictionary
phonetics = {
    # Time expressions
    "yesterday": "ˈjɛstərdeɪ", "last": "læst", "night": "naɪt", "week": "wiːk", 
    "month": "mʌnθ", "year": "jɪr", "ago": "əˈɡoʊ", "two": "tuː", "three": "θriː",
    "days": "deɪz", "weeks": "wiːks", "months": "mʌnθs", "years": "jɪrz",
    "in": "ɪn", "on": "ɑn", "at": "æt", "2020": "ˈtwɛnti ˈtwɛnti",
    "2021": "ˈtwɛnti ˈtwɛnti wʌn", "before": "bɪˈfɔr", "after": "ˈæftər",
    
    # Jobs (lesson 3)
    "teacher": "ˈtiːtʃər", "engineer": "ˌɛndʒɪˈnɪr", "nurse": "nɜrs", 
    "developer": "dɪˈvɛləpər", "office": "ˈɔfɪs", "factory": "ˈfæktəri",
    "hospital": "ˈhɑspɪtəl", "school": "skuːl", "meeting": "ˈmiːtɪŋ",
    "schedule": "ˈskɛdʒuːl", "doctor": "ˈdɑktər", "architect": "ˈɑrkɪtɛkt",
    "driver": "ˈdraɪvər", "taxi": "ˈtæksi", "programmer": "ˈproʊɡræmər",
    "manager": "ˈmænɪdʒər", "chef": "ʃɛf", "mechanic": "mɪˈkænɪk",
    
    # Adjectives (lesson 4)
    "tall": "tɔl", "tallest": "ˈtɔlɪst", "short": "ʃɔrt", "shortest": "ˈʃɔrtɪst",
    "big": "bɪɡ", "biggest": "ˈbɪɡɪst", "small": "smɔl", "smallest": "ˈsmɔlɪst",
    "old": "oʊld", "oldest": "ˈoʊldɪst", "young": "jʌŋ", "youngest": "ˈjʌŋɡɪst",
    "fast": "fæst", "fastest": "ˈfæstɪst", "slow": "sloʊ", "slowest": "ˈsloʊɪst",
    "expensive": "ɪkˈspɛnsɪv", "cheap": "tʃiːp", "beautiful": "ˈbjuːtɪfəl",
    "ugly": "ˈʌɡli", "hot": "hɑt", "cold": "koʊld", "warm": "wɔrm", "cool": "kuːl",
    
    # Verbs present/past (lesson 5)
    "go": "ɡoʊ", "went": "wɛnt", "gone": "ɡɔn", "do": "duː", "did": "dɪd", "done": "dʌn",
    "see": "siː", "saw": "sɔ", "seen": "siːn", "eat": "iːt", "ate": "eɪt", "eaten": "ˈiːtən",
    "take": "teɪk", "took": "tʊk", "taken": "ˈteɪkən", "give": "ɡɪv", "gave": "ɡeɪv",
    "make": "meɪk", "made": "meɪd", "come": "kʌm", "came": "keɪm", "know": "noʊ",
    "knew": "nuː", "known": "noʊn", "write": "raɪt", "wrote": "roʊt", "written": "ˈrɪtən",
    
    # Conditionals (lesson 6-7)
    "if": "ɪf", "would": "wʊd", "could": "kʊd", "should": "ʃʊd", "might": "maɪt",
    "have": "hæv", "had": "hæd", "been": "biːn", "were": "wɜr", "was": "wʌz",
    
    # Common words
    "the": "ðə", "a": "ə", "an": "æn", "and": "ænd", "or": "ɔr", "but": "bʌt",
    "to": "tuː", "of": "ʌv", "for": "fɔr", "with": "wɪð", "from": "frʌm",
    "this": "ðɪs", "that": "ðæt", "these": "ðiːz", "those": "ðoʊz",
    "my": "maɪ", "your": "jʊr", "his": "hɪz", "her": "hɜr", "their": "ðɛr",
    "work": "wɜrk", "study": "ˈstʌdi", "home": "hoʊm", "house": "haʊs",
    "time": "taɪm", "day": "deɪ", "today": "təˈdeɪ", "tomorrow": "təˈmɑroʊ",
}

def get_phonetic_for_phrase(phrase):
    """Get phonetic transcription for a word or phrase"""
    phrase = phrase.strip().lower()
    
    # Check if full phrase is in dict
    if phrase in phonetics:
        return phonetics[phrase]
    
    # Split and combine
    words = phrase.split()
    phonetic_parts = []
    
    for word in words:
        # Clean punctuation
        clean_word = re.sub(r'[^a-z0-9]', '', word)
        if clean_word in phonetics:
            phonetic_parts.append(phonetics[clean_word])
        else:
            # Try simple transformation
            phonetic_parts.append(clean_word)
    
    return " ".join(phonetic_parts) if phonetic_parts else "..."

def fix_vocab_phonetics(filepath):
    """Fix missing phonetics (/.../) in vocab files"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if has missing phonetics
    if '/.../</p>' not in content:
        return False
    
    # Pattern to find vocab cards with missing phonetics
    pattern = r'(<h3>)([^<]+)(</h3>\s*<p>[^<]+</p>\s*<p[^>]*>)/\.\.\./</p>'
    
    matches = list(re.finditer(pattern, content))
    
    if not matches:
        return False
    
    # Replace from end to start to preserve positions
    for match in reversed(matches):
        word = match.group(2).strip()
        phonetic = get_phonetic_for_phrase(word)
        
        # Replace /.../
        old_text = match.group(0)
        new_text = old_text.replace('/.../</p>', f'/{phonetic}/</p>')
        
        content = content[:match.start()] + new_text + content[match.end():]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True

# Process all vocab files
fixed_count = 0
total_checked = 0

print("🔍 Procurando arquivos com fonética faltando...\n")

for lesson_num in range(1, 13):
    lesson_dir = base_dir / f"lesson{lesson_num}"
    for vocab_num in range(1, 7):
        vocab_file = lesson_dir / f"vocab{vocab_num}.html"
        if vocab_file.exists():
            total_checked += 1
            try:
                if fix_vocab_phonetics(vocab_file):
                    fixed_count += 1
                    print(f"✓ Corrigido: lesson{lesson_num}/vocab{vocab_num}.html")
            except Exception as e:
                print(f"✗ Erro em {vocab_file}: {e}")

print(f"\n{'='*50}")
print(f"📊 RESULTADO:")
print(f"   Arquivos verificados: {total_checked}")
print(f"   Arquivos corrigidos: {fixed_count}")
print(f"✅ Concluído!")
