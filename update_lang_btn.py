import glob
import re

html_files = glob.glob('*.html')

desktop_btn_old = r'<button class="lang-btn text-gold-300/80 hover:text-gold-400 text-sm font-medium transition-colors">ID</button>'
desktop_btn_new = r'''<button class="lang-btn flex items-center gap-1.5 text-gold-300 hover:text-white text-sm font-medium transition-all border border-gold-500/50 px-3 py-1.5 rounded-full hover:bg-gold-500/20 hover:shadow-[0_0_10px_rgba(201,168,76,0.3)]">
        <i data-lucide="globe" class="w-4 h-4"></i>
        <span class="lang-text">ID</span>
      </button>'''

mobile_btn_old = r'<button class="lang-btn text-gray-200 hover:text-gold-400 py-2 text-sm font-medium transition-colors text-left">ID</button>'
mobile_btn_new = r'''<button class="lang-btn flex items-center gap-2 text-gray-200 hover:text-gold-400 py-2 text-sm font-medium transition-colors text-left w-full">
        <i data-lucide="globe" class="w-4 h-4"></i>
        <span class="lang-text">ID</span>
      </button>'''

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Replace desktop button
    content = content.replace(desktop_btn_old, desktop_btn_new)
    # Replace mobile button
    content = content.replace(mobile_btn_old, mobile_btn_new)
    
    # Let's also fix missing footer data-i18n attributes if they exist
    content = content.replace(
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors">FF&amp;E — Furniture &amp; Fixtures</a></li>',
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors" data-i18n="footer.ffe">FF&amp;E — Furniture &amp; Fixtures</a></li>'
    )
    content = content.replace(
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors">OS&amp;E — Operating Supplies</a></li>',
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors" data-i18n="footer.ose">OS&amp;E — Operating Supplies</a></li>'
    )
    content = content.replace(
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors">Wine &amp; Spirits</a></li>',
        '<li><a href="divisions.html" class="text-gray-400 hover:text-gold-400 transition-colors" data-i18n="footer.wine">Wine &amp; Spirits</a></li>'
    )
    content = content.replace(
        '<h4 class="text-white font-semibold mb-4">Contact</h4>',
        '<h4 class="text-white font-semibold mb-4" data-i18n="footer.contact">Contact</h4>'
    )

    with open(filepath, 'w') as f:
        f.write(content)

print("Updated lang-btn in all HTML files.")
