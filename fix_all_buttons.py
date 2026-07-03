import glob
import re

html_files = glob.glob('*.html')

desktop_replacement = r'''<button class="lang-btn flex items-center gap-2 px-3 py-1.5 text-sm font-semibold rounded-full border border-gold-500/50 hover:bg-gold-500/10 transition-all focus:outline-none group">
        <i data-lucide="globe" class="w-4 h-4 text-gold-400 group-hover:animate-pulse"></i>
        <span class="text-gray-300">Lang:</span>
        <span class="lang-text text-gold-400">ID</span>
      </button>'''

mobile_replacement = r'''<button class="lang-btn flex items-center gap-2 px-4 py-2 text-sm font-semibold rounded-full border border-gold-500/50 hover:bg-gold-500/10 transition-all focus:outline-none mt-2 w-max group">
        <i data-lucide="globe" class="w-4 h-4 text-gold-400"></i>
        <span class="text-gray-200">Language:</span>
        <span class="lang-text text-gold-400">ID</span>
      </button>'''

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()

    # The desktop navbar button
    # Match any button that has 'lang-btn' and is inside the desktop nav
    # We can rely on the fact that the mobile button is inside <div id="mobMenu"...
    
    # Let's just use regex to find all <button class="lang-btn... > ... </button>
    # and replace the first one with desktop_replacement, and second one with mobile_replacement.
    
    buttons = re.findall(r'<button[^>]*class="[^"]*lang-btn[^"]*"[^>]*>.*?</button>', content, re.DOTALL)
    
    if len(buttons) >= 2:
        content = content.replace(buttons[0], desktop_replacement)
        content = content.replace(buttons[1], mobile_replacement)
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Updated all lang buttons.")
