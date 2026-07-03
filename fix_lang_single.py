import glob
import re

html_files = glob.glob('*.html')

desktop_btn_pattern = r'<div class="flex items-center bg-navy-800/80 rounded-full border border-gold-500/30 p-0\.5">\s*<button class="lang-btn-en px-3 py-1 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="en">EN</button>\s*<button class="lang-btn-id px-3 py-1 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="id">ID</button>\s*</div>'

desktop_btn_new = r'''<button class="lang-btn flex items-center gap-2 px-3 py-1.5 text-sm font-semibold rounded-full border border-gold-500/50 hover:bg-gold-500/10 transition-all focus:outline-none group">
        <i data-lucide="globe" class="w-4 h-4 text-gold-400 group-hover:animate-pulse"></i>
        <span class="text-gray-300">Lang:</span>
        <span class="lang-text text-gold-400">ID</span>
      </button>'''

mobile_btn_pattern = r'<div class="flex items-center bg-navy-800 rounded-full border border-gold-500/30 p-0\.5 my-2 w-max">\s*<button class="lang-btn-en px-4 py-1\.5 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="en">EN</button>\s*<button class="lang-btn-id px-4 py-1\.5 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="id">ID</button>\s*</div>'

mobile_btn_new = r'''<button class="lang-btn flex items-center gap-2 px-4 py-2 text-sm font-semibold rounded-full border border-gold-500/50 hover:bg-gold-500/10 transition-all focus:outline-none mt-2 w-max group">
        <i data-lucide="globe" class="w-4 h-4 text-gold-400"></i>
        <span class="text-gray-200">Language:</span>
        <span class="lang-text text-gold-400">ID</span>
      </button>'''

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    content = re.sub(desktop_btn_pattern, desktop_btn_new, content)
    content = re.sub(mobile_btn_pattern, mobile_btn_new, content)
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Updated HTML files to single button design.")
