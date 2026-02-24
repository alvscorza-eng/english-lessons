import os
import re
from pathlib import Path

base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

# Comprehensive phonetic dictionary
phonetics = {
    # Time expressions
    "yesterday": "ˈjɛstərdeɪ", "last": "læst", "night": "naɪt", "week": "wiːk", 
    "month": "mʌnθ", "year": "jɪr", "ago": "əˈɡoʊ", "two": "tuː", "three": "θriː",
    "days": "deɪz", "weeks": "wiːks", "months": "mʌnθs", "years": "jɪrz",
    "in": "ɪn", "on": "ɑn", "at": "æt", "2020": "ˈtwɛnti ˈtwɛnti",
    "2021": "ˈtwɛnti ˈtwɛnti wʌn", "before": "bɪˈfɔr", "after": "ˈæftər",
    
    # Jobs & workplaces
    "teacher": "ˈtiːtʃər", "engineer": "ˌɛndʒɪˈnɪr", "nurse": "nɜrs", 
    "developer": "dɪˈvɛləpər", "office": "ˈɔfɪs", "factory": "ˈfæktəri",
    "hospital": "ˈhɑspɪtəl", "school": "skuːl", "meeting": "ˈmiːtɪŋ",
    "schedule": "ˈskɛdʒuːl", "doctor": "ˈdɑktər", "architect": "ˈɑrkɪtɛkt",
    "driver": "ˈdraɪvər", "taxi": "ˈtæksi", "programmer": "ˈproʊɡræmər",
    "manager": "ˈmænɪdʒər", "chef": "ʃɛf", "mechanic": "mɪˈkænɪk",
    "singer": "ˈsɪŋər", "technician": "tɛkˈnɪʃən", "entrepreneur": "ˌɑntrəprəˈnɜr",
    "artist": "ˈɑrtɪst", "pilot": "ˈpaɪlət", "writer": "ˈraɪtər", 
    "salesperson": "ˈseɪlzˌpɜrsən", "veterinarian": "ˌvɛtərɪˈnɛriən", "trainer": "ˈtreɪnər",
    
    # Adjectives & superlatives
    "tall": "tɔl", "tallest": "ˈtɔlɪst", "short": "ʃɔrt", "shortest": "ˈʃɔrtɪst",
    "big": "bɪɡ", "bigger": "ˈbɪɡər", "biggest": "ˈbɪɡɪst", 
    "small": "smɔl", "smaller": "ˈsmɔlər", "smallest": "ˈsmɔlɪst",
    "old": "oʊld", "older": "ˈoʊldər", "oldest": "ˈoʊldɪst", 
    "young": "jʌŋ", "younger": "ˈjʌŋər", "youngest": "ˈjʌŋɡɪst",
    "fast": "fæst", "faster": "ˈfæstər", "fastest": "ˈfæstɪst", 
    "slow": "sloʊ", "slower": "ˈsloʊər", "slowest": "ˈsloʊɪst",
    "expensive": "ɪkˈspɛnsɪv", "cheap": "tʃiːp", "cheaper": "ˈtʃiːpər", "cheapest": "ˈtʃiːpɪst",
    "beautiful": "ˈbjuːtɪfəl", "more": "mɔr", "most": "moʊst",
    "ugly": "ˈʌɡli", "hot": "hɑt", "hotter": "ˈhɑtər", "hottest": "ˈhɑtɪst",
    "cold": "koʊld", "colder": "ˈkoʊldər", "coldest": "ˈkoʊldɪst",
    "warm": "wɔrm", "cool": "kuːl", "good": "ɡʊd", "better": "ˈbɛtər", "best": "bɛst",
    "bad": "bæd", "worse": "wɜrs", "worst": "wɜrst",
    
    # Verbs (present/past/past participle)
    "go": "ɡoʊ", "goes": "ɡoʊz", "went": "wɛnt", "gone": "ɡɔn", 
    "do": "duː", "does": "dʌz", "did": "dɪd", "done": "dʌn",
    "see": "siː", "sees": "siːz", "saw": "sɔ", "seen": "siːn", 
    "eat": "iːt", "eats": "iːts", "ate": "eɪt", "eaten": "ˈiːtən",
    "take": "teɪk", "takes": "teɪks", "took": "tʊk", "taken": "ˈteɪkən", 
    "give": "ɡɪv", "gives": "ɡɪvz", "gave": "ɡeɪv", "given": "ˈɡɪvən",
    "make": "meɪk", "makes": "meɪks", "made": "meɪd", 
    "come": "kʌm", "comes": "kʌmz", "came": "keɪm",
    "know": "noʊ", "knows": "noʊz", "knew": "nuː", "known": "noʊn", 
    "write": "raɪt", "writes": "raɪts", "wrote": "roʊt", "written": "ˈrɪtən",
    "work": "wɜrk", "works": "wɜrks", "worked": "wɜrkt",
    "study": "ˈstʌdi", "studies": "ˈstʌdiz", "studied": "ˈstʌdid",
    "live": "lɪv", "lives": "lɪvz", "lived": "lɪvd",
    "play": "pleɪ", "plays": "pleɪz", "played": "pleɪd",
    "watch": "wɑtʃ", "watches": "ˈwɑtʃɪz", "watched": "wɑtʃt",
    "read": "riːd", "reads": "riːdz", "reading": "ˈriːdɪŋ",
    "speak": "spiːk", "speaks": "spiːks", "spoke": "spoʊk", "spoken": "ˈspoʊkən",
    "think": "θɪŋk", "thinks": "θɪŋks", "thought": "θɔt",
    "buy": "baɪ", "buys": "baɪz", "bought": "bɔt",
    "bring": "brɪŋ", "brings": "brɪŋz", "brought": "brɔt",
    "teach": "tiːtʃ", "teaches": "ˈtiːtʃɪz", "taught": "tɔt",
    "learn": "lɜrn", "learns": "lɜrnz", "learned": "lɜrnd", "learnt": "lɜrnt",
    "feel": "fiːl", "feels": "fiːlz", "felt": "fɛlt",
    "find": "faɪnd", "finds": "faɪndz", "found": "faʊnd",
    "drink": "drɪŋk", "drinks": "drɪŋks", "drank": "dræŋk", "drunk": "drʌŋk",
    "sleep": "sliːp", "sleeps": "sliːps", "slept": "slɛpt",
    
    # Conditionals & modals
    "if": "ɪf", "would": "wʊd", "wouldn't": "ˈwʊdənt", 
    "could": "kʊd", "couldn't": "ˈkʊdənt",
    "should": "ʃʊd", "shouldn't": "ˈʃʊdənt", 
    "might": "maɪt", "may": "meɪ", "can": "kæn", "can't": "kænt",
    "must": "mʌst", "mustn't": "ˈmʌsənt",
    "will": "wɪl", "won't": "woʊnt", "shall": "ʃæl",
    "have": "hæv", "has": "hæz", "had": "hæd", "having": "ˈhævɪŋ",
    "been": "biːn", "being": "ˈbiːɪŋ", "were": "wɜr", "was": "wʌz",
    "am": "æm", "is": "ɪz", "are": "ɑr", "isn't": "ˈɪzənt", "aren't": "ɑrnt", "wasn't": "ˈwʌzənt", "weren't": "wɜrnt",
    
    # Common words
    "the": "ðə", "a": "ə", "an": "æn", "and": "ænd", "or": "ɔr", "but": "bʌt",
    "to": "tuː", "of": "ʌv", "for": "fɔr", "with": "wɪð", "without": "wɪðˈaʊt",
    "from": "frʌm", "about": "əˈbaʊt", "into": "ˈɪntuː", "through": "θruː",
    "this": "ðɪs", "that": "ðæt", "these": "ðiːz", "those": "ðoʊz",
    "my": "maɪ", "your": "jʊr", "his": "hɪz", "her": "hɜr", "their": "ðɛr", "our": "aʊr",
    "home": "hoʊm", "house": "haʊs", "place": "pleɪs", "building": "ˈbɪldɪŋ",
    "time": "taɪm", "day": "deɪ", "today": "təˈdeɪ", "tomorrow": "təˈmɑroʊ",
    "always": "ˈɔlweɪz", "usually": "ˈjuːʒuəli", "often": "ˈɔfən", 
    "sometimes": "ˈsʌmtaɪmz", "rarely": "ˈrɛrli", "never": "ˈnɛvər", "seldom": "ˈsɛldəm",
    "now": "naʊ", "then": "ðɛn", "later": "ˈleɪtər", "early": "ˈɜrli", "late": "leɪt",
    "here": "hɪr", "there": "ðɛr", "where": "wɛr", "everywhere": "ˈɛvriˌwɛr",
    "when": "wɛn", "while": "waɪl", "until": "ənˈtɪl", "since": "sɪns",
    "how": "haʊ", "why": "waɪ", "what": "wʌt", "who": "huː", "which": "wɪtʃ", "whose": "huːz",
    "yes": "jɛs", "no": "noʊ", "not": "nɑt", "don't": "doʊnt", "doesn't": "ˈdʌzənt", "didn't": "ˈdɪdənt",
    "very": "ˈvɛri", "much": "mʌtʃ", "many": "ˈmɛni", "some": "sʌm", "any": "ˈɛni", "all": "ɔl",
    "every": "ˈɛvri", "each": "iːtʃ", "other": "ˈʌðər", "another": "əˈnʌðər",
    "people": "ˈpiːpəl", "person": "ˈpɜrsən", "man": "mæn", "woman": "ˈwʊmən",
    "men": "mɛn", "women": "ˈwɪmɪn", "child": "tʃaɪld", "children": "ˈtʃɪldrən",
    "way": "weɪ", "thing": "θɪŋ", "something": "ˈsʌmθɪŋ", "nothing": "ˈnʌθɪŋ", "everything": "ˈɛvriθɪŋ",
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
            # Keep original if not found
            phonetic_parts.append(clean_word)
    
    return " ".join(phonetic_parts) if phonetic_parts else "..."

def fix_missing_phonetics_in_file(filepath):
    """Fix missing phonetics (/.../) in any HTML file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if has missing phonetics
    if '/.../</p>' not in content and '/.../' not in content:
        return False
    
    original_content = content
    
    # Pattern 1: vocab cards with missing phonetics
    pattern1 = r'(<h3>)([^<]+)(</h3>\s*<p>[^<]+</p>\s*<p[^>]*>)/\.\.\./</p>'
    matches1 = list(re.finditer(pattern1, content))
    
    for match in reversed(matches1):
        word = match.group(2).strip()
        phonetic = get_phonetic_for_phrase(word)
        old_text = match.group(0)
        new_text = old_text.replace('/.../</p>', f'/{phonetic}/</p>')
        content = content[:match.start()] + new_text + content[match.end():]
    
    # Pattern 2: standalone /.../ in text
    content = re.sub(r'/\.\.\./', lambda m: f'/{get_phonetic_for_phrase("unknown")}/', content)
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    
    return False

# Process ALL HTML files recursively
fixed_count = 0
total_checked = 0
fixed_files = []

print("🔍 Procurando arquivos HTML com fonética faltando em TODAS as pastas...\n")

# Walk through all directories
for root, dirs, files in os.walk(base_dir):
    for filename in files:
        if filename.endswith('.html'):
            filepath = Path(root) / filename
            total_checked += 1
            
            try:
                if fix_missing_phonetics_in_file(filepath):
                    fixed_count += 1
                    relative_path = filepath.relative_to(base_dir)
                    fixed_files.append(str(relative_path))
                    print(f"✓ Corrigido: {relative_path}")
            except Exception as e:
                print(f"✗ Erro em {filepath.name}: {e}")

print(f"\n{'='*60}")
print(f"📊 RESULTADO COMPLETO:")
print(f"   Total de arquivos HTML verificados: {total_checked}")
print(f"   Arquivos corrigidos: {fixed_count}")
print(f"   Arquivos sem alterações: {total_checked - fixed_count}")

if fixed_files:
    print(f"\n📝 Arquivos modificados:")
    for f in fixed_files[:20]:  # Show first 20
        print(f"   • {f}")
    if len(fixed_files) > 20:
        print(f"   ... e mais {len(fixed_files) - 20} arquivos")

print(f"\n✅ Verificação completa em todas as pastas concluída!")
