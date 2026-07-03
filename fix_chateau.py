import re

html_file = 'partners.html'
with open(html_file, 'r') as f:
    content = f.read()

name = "ChÃ¢teau Beaumont"
new_url = "https://loremflickr.com/cache/resized/65535_54243889774_6d278042a5_c_800_450_nofilter.jpg"

h4_idx = content.find(f">{name}<")
if h4_idx != -1:
    img_src_idx = content.rfind('<img src="', 0, h4_idx)
    if img_src_idx != -1:
        src_start = img_src_idx + len('<img src="')
        src_end = content.find('"', src_start)
        content = content[:src_start] + new_url + content[src_end:]
        # also fix the mojibake
        content = content.replace("ChÃ¢teau Beaumont", "Château Beaumont")

with open(html_file, 'w') as f:
    f.write(content)
