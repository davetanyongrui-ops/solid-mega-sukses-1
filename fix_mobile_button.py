import glob
import re

html_files = glob.glob('*.html')

mobile_replacement = r'''<button class="lang-btn flex items-center gap-2 px-4 py-2 text-sm font-semibold rounded-full border border-gold-500/50 hover:bg-gold-500/10 transition-all focus:outline-none mt-2 w-max group">
        <i data-lucide="globe" class="w-4 h-4 text-gold-400"></i>
        <span class="text-gray-200">Language:</span>
        <span class="lang-text text-gold-400">ID</span>
      </button>'''

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()

    # Split by id="mobMenu"
    if 'id="mobMenu"' in content:
        parts = content.split('id="mobMenu"')
        top = parts[0]
        bottom = 'id="mobMenu"' + parts[1]
        
        # Replace the first lang-btn in the bottom part
        bottom = re.sub(r'<button[^>]*class="[^"]*lang-btn[^"]*"[^>]*>.*?</button>', mobile_replacement, bottom, count=1, flags=re.DOTALL)
        
        content = top + bottom
        
        with open(filepath, 'w') as f:
            f.write(content)

print("Fixed mobile buttons.")
