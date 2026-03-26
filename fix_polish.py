import os
import re

folders = ['en', 'fr', 'nl']
root = r'C:\Users\OPR-NET\.gemini\antigravity\scratch\paintball-website'

def fix_file(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # 1. Fix corrupted Euro symbol
    new_content = content.replace('â‚¬', '€')
    
    # 2. Add redesign.css if missing
    if 'redesign.css' not in new_content:
        link_tag = '    <link rel="stylesheet" href="../css/redesign.css">'
        if 'styles.css">' in new_content:
            new_content = new_content.replace('link rel="stylesheet" href="../css/styles.css">', 
                                            'link rel="stylesheet" href="../css/styles.css">\n' + link_tag)
    
    if content != new_content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {path}")

for folder in folders:
    folder_path = os.path.join(root, folder)
    if not os.path.exists(folder_path):
        continue
    for dirpath, dirnames, filenames in os.walk(folder_path):
        for filename in filenames:
            if filename.endswith('.html'):
                fix_file(os.path.join(dirpath, filename))
