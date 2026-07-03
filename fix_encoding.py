import glob
import os

files = glob.glob('*.html') + glob.glob('*.js')

replacements = {
    "â€“": "—",       # En dash often corrupted to this or â€”
    "â€”": "—",       # Em dash
    "â€™": "'",        # Right single quotation mark
    "â€œ": '"',        # Left double quotation mark
    "â€": '"',        # Right double quotation mark
    "&amp;amp;": "&amp;",
    "&amp;": "&",      # In HTML files, &amp; is usually fine, but if it's causing issues, replacing with & is safer in modern HTML5 unless it's strictly XML. But in JS strings, we DEFINITELY want & if we use textContent.
    "ChÃ¢teau": "Château"
}

# Wait, if we replace &amp; with & in HTML, the browser parses it perfectly fine (e.g., FF&E).
# It's actually much safer to just use & everywhere to prevent textContent double escaping.
# Let's also check for other mojibake.

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    for old, new in replacements.items():
        content = content.replace(old, new)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed encoding issues in all files.")
