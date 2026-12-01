import os

line = "v2.4.1 (#LATER-214): Known issue: 'reply properly later' queue holds 214 unread texts. Oldest is 8 months old; draft still says 'sorry, just saw this'."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(line)
