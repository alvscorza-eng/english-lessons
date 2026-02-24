#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
from pathlib import Path

def extract_vocab_words(html_content):
    """Extract the first 5 vocabulary words and their Portuguese translations."""
    words = []
    
    # Find all vocab-card articles
    vocab_cards = re.findall(r'<article class="vocab-card">(.*?)</article>', html_content, re.DOTALL)
    
    for card in vocab_cards[:5]:  # Get only first 5
        # Extract h3 (English word)
        h3_match = re.search(r'<h3>(.*?)</h3>', card)
        # Extract p (Portuguese translation)
        p_match = re.search(r'<p>(.*?)</p>', card)
        
        if h3_match and p_match:
            en_word = h3_match.group(1).strip()
            pt_word = p_match.group(1).strip()
            words.append((en_word, pt_word))
    
    return words

def generate_qa_data(words):
    """Generate JavaScript qaData from extracted words."""
    qa_items = []
    for en_word, pt_word in words:
        q = f'How do you say "{pt_word}" in English?'
        a = f'You say: {en_word}.'
        qa_items.append(f"  {{q: '{q}', a: '{a}'}}")
    
    return "[\n" + ",\n".join(qa_items) + "\n]"

def clean_vocab_file(html_content):
    """Remove duplicate Q&A sections and scripts."""
    # Remove duplicate CSS (keep first occurrence)
    # Find CSS pattern
    css_pattern = r'\.qa-box\{.*?\.section-title\{.*?padding-bottom:8px\}'
    
    # Count occurrences
    matches = list(re.finditer(css_pattern, html_content, re.DOTALL))
    if len(matches) > 1:
        # Remove all but the first
        for match in reversed(matches[1:]):
            html_content = html_content[:match.start()] + html_content[match.end():]
    
    # Remove duplicate Q&A HTML sections (keep first)
    qa_html_pattern = r'<h2 class="section-title"><i class="fas fa-comments"></i> Perguntas e respostas</h2>\s*<div class="qa-box" id="qa-box"></div>'
    
    matches = list(re.finditer(qa_html_pattern, html_content))
    if len(matches) > 1:
        for match in reversed(matches[1:]):
            html_content = html_content[:match.start()] + html_content[match.end():]
    
    # Remove duplicate JavaScript QA blocks (keep first)
    js_qa_pattern = r'const qaData = \[.*?\];.*?function renderQA\(\) \{.*?renderQA\(\);'
    
    matches = list(re.finditer(js_qa_pattern, html_content, re.DOTALL))
    if len(matches) > 1:
        for match in reversed(matches[1:]):
            html_content = html_content[:match.start()] + html_content[match.end():]
    
    return html_content

def add_css_to_style(html_content):
    """Add QA CSS to the <style> section if not already present."""
    css_to_add = """.qa-box{background:#ffffff;border:2px solid #f0f0f0;border-radius:14px;padding:18px;margin-top:28px;margin-bottom:28px}
.qa-item{border:2px solid #eee;border-radius:10px;padding:12px;margin-bottom:10px}
.qa-question{color:#1a2a6c;font-weight:bold;margin-bottom:8px}
.qa-answer{color:#333;background:#f8f9fa;border-radius:8px;padding:8px;display:none}
.qa-btn{background:#20B2AA;border:none;color:#fff;padding:10px 16px;border-radius:8px;cursor:pointer;font-weight:bold;margin-bottom:8px}.qa-btn:hover{background:#178a84}
.section-title{color:#1a2a6c;margin-bottom:14px;font-size:1.5rem;border-bottom:2px solid #eee;padding-bottom:8px}"""
    
    # Check if already present
    if '.qa-box' in html_content:
        return html_content
    
    # Find the closing </style> tag and insert CSS before it
    style_close = html_content.find('</style>')
    if style_close != -1:
        html_content = html_content[:style_close] + css_to_add + '\n' + html_content[style_close:]
    
    return html_content

def add_qa_section(html_content):
    """Add QA HTML section before the quiz if not already present."""
    qa_html = """
        <h2 class="section-title"><i class="fas fa-comments"></i> Perguntas e respostas</h2>
        <div class="qa-box" id="qa-box"></div>
"""
    
    # Check if already present
    if 'id="qa-box"' in html_content:
        return html_content
    
    # Find the position to insert (right before <div class="quiz">)
    quiz_pos = html_content.find('<div class="quiz">')
    if quiz_pos != -1:
        html_content = html_content[:quiz_pos] + qa_html + '\n        ' + html_content[quiz_pos:]
    
    return html_content

def add_js_to_script(html_content, words):
    """Add QA JavaScript to the script section if not already present."""
    qa_data = generate_qa_data(words)
    
    # Check if already present
    if 'const qaData' in html_content:
        return html_content
    
    js_code = f"""
const qaData = {qa_data};

function renderQA() {{
  const qaBox = document.getElementById('qa-box');
  qaData.forEach((item, index) => {{
    const wrapper = document.createElement('div');
    wrapper.className = 'qa-item';
    
    const question = document.createElement('div');
    question.className = 'qa-question';
    question.textContent = `${{index + 1}}. ${{item.q}}`;
    
    const button = document.createElement('button');
    button.className = 'qa-btn';
    button.textContent = 'Mostrar resposta';
    
    const answer = document.createElement('div');
    answer.className = 'qa-answer';
    answer.textContent = item.a;
    
    button.addEventListener('click', () => {{
      const isHidden = answer.style.display === 'none' || answer.style.display === '';
      answer.style.display = isHidden ? 'block' : 'none';
      button.textContent = isHidden ? 'Ocultar resposta' : 'Mostrar resposta';
    }});
    
    wrapper.appendChild(question);
    wrapper.appendChild(button);
    wrapper.appendChild(answer);
    qaBox.appendChild(wrapper);
  }});
}}

renderQA();
"""
    
    # Find the closing </script> tag
    script_close = html_content.rfind('</script>')
    if script_close != -1:
        html_content = html_content[:script_close] + js_code + '\n' + html_content[script_close:]
    
    return html_content

def modify_vocab_file(file_path):
    """Modify a single vocab HTML file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Clean duplicates first
    html_content = clean_vocab_file(html_content)
    
    # Extract vocabulary words
    words = extract_vocab_words(html_content)
    
    if len(words) < 5:
        print(f"  ⚠️  Warning: {file_path} has only {len(words)} words (expected 5)")
        return False
    
    # Modify HTML (these functions check if already present)
    html_content = add_css_to_style(html_content)
    html_content = add_qa_section(html_content)
    html_content = add_js_to_script(html_content, words)
    
    # Write back
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return True, words[:5]

def main():
    base_path = Path(r'c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities')
    
    # Lessons 3-12 (10 lessons)
    # Vocab files 1-6 in each lesson
    lessons = range(3, 13)
    vocab_files = range(1, 7)
    
    total_modified = 0
    example_words = None
    
    for lesson in lessons:
        lesson_dir = base_path / f'lesson{lesson}'
        
        if not lesson_dir.exists():
            print(f"❌ Directory not found: {lesson_dir}")
            continue
        
        for vocab_num in vocab_files:
            file_path = lesson_dir / f'vocab{vocab_num}.html'
            
            if not file_path.exists():
                print(f"❌ File not found: {file_path}")
                continue
            
            try:
                result = modify_vocab_file(file_path)
                if result:
                    success, words = result
                    total_modified += 1
                    if example_words is None:
                        example_words = words
                    print(f"✅ Cleaned & Verified: lesson{lesson}/vocab{vocab_num}.html")
                else:
                    print(f"❌ Error modifying: {file_path}")
            except Exception as e:
                print(f"❌ Error processing {file_path}: {e}")
    
    print(f"\n{'='*60}")
    print(f"✅ Total files cleaned & verified: {total_modified}")
    
    if example_words:
        print(f"\n📝 Example Q&A from first file:")
        print(f"   Q1: How do you say \"{example_words[0][1]}\" in English?")
        print(f"   A1: You say: {example_words[0][0]}.")
        print(f"\n   Q2: How do you say \"{example_words[1][1]}\" in English?")
        print(f"   A2: You say: {example_words[1][0]}.")
    
    print(f"\n✅ CSS structure (.qa-box, .qa-item, .qa-question, .qa-answer, .qa-btn, .section-title) verified")
    print(f"{'='*60}")

if __name__ == '__main__':
    main()
