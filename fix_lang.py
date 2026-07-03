import glob
import re

html_files = glob.glob('*.html')

desktop_btn_pattern = r'<button class="lang-btn flex items-center gap-1.5 text-gold-300 hover:text-white text-sm font-medium transition-all border border-gold-500/50 px-3 py-1.5 rounded-full hover:bg-gold-500/20 hover:shadow-\[0_0_10px_rgba\(201,168,76,0.3\)\]">\s*<i data-lucide="globe" class="w-4 h-4"></i>\s*<span class="lang-text">ID</span>\s*</button>'

desktop_btn_new = r'''<div class="flex items-center bg-navy-800/80 rounded-full border border-gold-500/30 p-0.5">
        <button class="lang-btn-en px-3 py-1 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="en">EN</button>
        <button class="lang-btn-id px-3 py-1 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="id">ID</button>
      </div>'''

mobile_btn_pattern = r'<button class="lang-btn flex items-center gap-2 text-gray-200 hover:text-gold-400 py-2 text-sm font-medium transition-colors text-left w-full">\s*<i data-lucide="globe" class="w-4 h-4"></i>\s*<span class="lang-text">ID</span>\s*</button>'

mobile_btn_new = r'''<div class="flex items-center bg-navy-800 rounded-full border border-gold-500/30 p-0.5 my-2 w-max">
        <button class="lang-btn-en px-4 py-1.5 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="en">EN</button>
        <button class="lang-btn-id px-4 py-1.5 text-xs font-bold rounded-full transition-colors focus:outline-none" data-lang="id">ID</button>
      </div>'''

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    content = re.sub(desktop_btn_pattern, desktop_btn_new, content)
    content = re.sub(mobile_btn_pattern, mobile_btn_new, content)
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Updated HTML files.")
