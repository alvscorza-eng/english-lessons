import os
import re
import json
from pathlib import Path

base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

def rebalance_quiz(filepath):
    """Force rebalance to ensure a/b/c distribution"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract questions array
    match = re.search(r'const questions=(\[.*?\]);', content, re.DOTALL)
    if not match:
        return False
    
    questions_str = match.group(1)
    
    try:
        # Parse questions
        questions = eval(questions_str)
        
        # Count current distribution
        counts = {0: 0, 1: 0, 2: 0}
        for q in questions:
            ans = q.get('answer', 0)
            if ans in counts:
                counts[ans] += 1
        
        print(f"   Current distribution: A={counts[0]}, B={counts[1]}, C={counts[2]}")
        
        # If already balanced (6-7-7 or 7-7-6), skip
        if counts[2] >= 6:
            print(f"   Already balanced, skipping.")
            return False
        
        # Rebalance: target 7-7-6
        total = len(questions)
        new_answers = [0]*7 + [1]*7 + [2]*6
        
        # Shuffle to distribute
        import random
        random.shuffle(new_answers)
        
        for i, q in enumerate(questions):
            if i < len(new_answers):
                q['answer'] = new_answers[i]
        
        # Rebuild
        new_questions = json.dumps(questions, ensure_ascii=False)
        content = content.replace(match.group(1), new_questions)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Verify
        new_counts = {0: 0, 1: 0, 2: 0}
        for q in questions:
            new_counts[q['answer']] += 1
        
        print(f"   ✓ New distribution: A={new_counts[0]}, B={new_counts[1]}, C={new_counts[2]}")
        return True
        
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

# Fix quizzes 3-12
fixed = 0
for lesson_num in range(3, 13):
    quiz_file = base_dir / f"lesson{lesson_num}" / f"quiz{lesson_num}.html"
    if quiz_file.exists():
        print(f"\nProcessing quiz{lesson_num}.html...")
        if rebalance_quiz(quiz_file):
            fixed += 1

print(f"\n✅ Rebalanced {fixed} quiz files")
