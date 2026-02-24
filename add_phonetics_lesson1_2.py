import os
import re
from pathlib import Path

base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

# Extended phonetic dictionary
phonetics = {
    # Numbers
    "zero": "ˈzɪroʊ", "one": "wʌn", "two": "tuː", "three": "θriː", "four": "fɔr",
    "five": "faɪv", "six": "sɪks", "seven": "ˈsɛvən", "eight": "eɪt", "nine": "naɪn", "ten": "tɛn",
    
    # Days
    "monday": "ˈmʌndeɪ", "tuesday": "ˈtuːzdeɪ", "wednesday": "ˈwɛnzdeɪ", 
    "thursday": "ˈθɜrzdeɪ", "friday": "ˈfraɪdeɪ", "saturday": "ˈsætərdeɪ", "sunday": "ˈsʌndeɪ",
    
    # Countries
    "brazil": "brəˈzɪl", "canada": "ˈkænədə", "china": "ˈtʃaɪnə", "france": "fræns",
    "germany": "ˈdʒɜrməni", "india": "ˈɪndiə", "japan": "dʒəˈpæn", "mexico": "ˈmɛksɪkoʊ",
    "russia": "ˈrʌʃə", "spain": "speɪn", "usa": "juː-ɛs-eɪ", "england": "ˈɪŋɡlənd",
    
    # Greetings
    "hello": "həˈloʊ", "hi": "haɪ", "goodbye": "ɡʊdˈbaɪ", "bye": "baɪ",
    "good morning": "ɡʊd ˈmɔrnɪŋ", "good afternoon": "ɡʊd ˌæftərˈnuːn",
    "good evening": "ɡʊd ˈiːvnɪŋ", "good night": "ɡʊd naɪt",
    "see you later": "siː juː ˈleɪtər", "see you": "siː juː",
    
    # Jobs
    "teacher": "ˈtiːtʃər", "engineer": "ˌɛndʒɪˈnɪr", "nurse": "nɜrs", "developer": "dɪˈvɛləpər",
    "doctor": "ˈdɑktər", "architect": "ˈɑrkɪtɛkt", "driver": "ˈdraɪvər", "taxi": "ˈtæksi",
    "programmer": "ˈproʊɡræmər", "manager": "ˈmænɪdʒər", "chef": "ʃɛf", "mechanic": "mɪˈkænɪk",
    "singer": "ˈsɪŋər", "technician": "tɛkˈnɪʃən", "entrepreneur": "ˌɑntrəprəˈnɜr",
    "artist": "ˈɑrtɪst", "pilot": "ˈpaɪlət", "writer": "ˈraɪtər", "salesperson": "ˈseɪlzˌpɜrsən",
    "veterinarian": "ˌvɛtərɪˈnɛriən", "trainer": "ˈtreɪnər", "event": "ɪˈvɛnt", "organizer": "ˈɔrɡəˌnaɪzər",
    
    # Places
    "office": "ˈɔfɪs", "factory": "ˈfæktəri", "hospital": "ˈhɑspɪtəl", "school": "skuːl",
    "meeting": "ˈmiːtɪŋ", "schedule": "ˈskɛdʒuːl", "restaurant": "ˈrɛstərɑnt", "store": "stɔr",
    
    # Common
    "yes": "jɛs", "no": "noʊ", "please": "pliːz", "thank you": "θæŋk juː", "thanks": "θæŋks",
}

def add_phonetic_lesson1_2(filepath):
    """Add phonetics to lesson1/2 structure (different format)"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern: <article class="vocab-card"><h3>Word</h3><p>meaning</p>
    # We need to add phonetic after <p>meaning</p>
    pattern = r'(<article class="vocab-card"><h3>)([^<]+)(</h3><p>)([^<]+)(</p>)'
    
    def add_phonetic(match):
        prefix = match.group(1)
        word = match.group(2).strip().lower()
        mid = match.group(3)
        meaning = match.group(4)
        suffix = match.group(5)
        
        phonetic = phonetics.get(word, "...")
        phonetic_line = f'<p style="font-size: 0.85rem; color: #999; font-style: italic;">/{phonetic}/</p>'
        
        return f'{prefix}{match.group(2)}{mid}{meaning}{suffix}{phonetic_line}'
    
    # Only add if not already present
    if 'font-style: italic;' not in content:
        content = re.sub(pattern, add_phonetic, content)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

# Process lesson1 and lesson2
count = 0
for lesson_num in [1, 2]:
    lesson_dir = base_dir / f"lesson{lesson_num}"
    for vocab_num in range(1, 7):
        vocab_file = lesson_dir / f"vocab{vocab_num}.html"
        if vocab_file.exists():
            try:
                if add_phonetic_lesson1_2(vocab_file):
                    count += 1
                    print(f"✓ Added phonetics to lesson{lesson_num}/vocab{vocab_num}.html")
                else:
                    print(f"  Already has phonetics: lesson{lesson_num}/vocab{vocab_num}.html")
            except Exception as e:
                print(f"✗ Error with {vocab_file}: {e}")

print(f"\n✅ Modified {count} files from lessons 1-2")
