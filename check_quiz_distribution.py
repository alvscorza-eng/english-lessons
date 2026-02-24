import json
import re
from pathlib import Path

base_dir = Path(r"c:\Users\User\Desktop\English Study\EnglishHub\Lessons\activities")

print("📊 QUIZ ANSWER DISTRIBUTION REPORT\n")
print("=" * 50)

for lesson_num in range(3, 13):
    quiz_file = base_dir / f"lesson{lesson_num}" / f"quiz{lesson_num}.html"
    
    if quiz_file.exists():
        with open(quiz_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        match = re.search(r'const questions=(\[.*?\]);', content, re.DOTALL)
        if match:
            try:
                questions = eval(match.group(1))
                
                counts = {0: 0, 1: 0, 2: 0}
                for q in questions:
                    ans = q.get('answer', 0)
                    if ans in counts:
                        counts[ans] += 1
                
                total = sum(counts.values())
                print(f"\n📝 Lesson {lesson_num} Quiz")
                print(f"   • Option A (index 0): {counts[0]} questions")
                print(f"   • Option B (index 1): {counts[1]} questions")
                print(f"   • Option C (index 2): {counts[2]} questions")
                print(f"   • Total: {total} questions")
                
                # Check balance
                if counts[2] >= 6 and max(counts.values()) <= 7:
                    print(f"   ✅ BALANCED")
                else:
                    print(f"   ⚠️ NEEDS REBALANCING")
                    
            except Exception as e:
                print(f"\n❌ Lesson {lesson_num}: Error - {e}")

print("\n" + "=" * 50)
print("✅ Report complete!")
