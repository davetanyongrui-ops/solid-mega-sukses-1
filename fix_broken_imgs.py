import urllib.request
import re

html_file = 'partners.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

def resolve_lorem(url):
    try:
        req = urllib.request.Request(url, method='HEAD')
        resp = urllib.request.urlopen(req)
        return resp.url
    except:
        return url

carrara_url = resolve_lorem("https://loremflickr.com/800/450/marble,texture?lock=2")
textura_url = resolve_lorem("https://loremflickr.com/800/450/fabric,upholstery?lock=2")

mapping = {
    "Carrara Stone Co.": carrara_url,
    "Textura Fabrics": textura_url
}

for name, new_url in mapping.items():
    h4_idx = content.find(f">{name}<")
    if h4_idx == -1:
        print(f"Could not find {name}")
        continue
    
    img_src_idx = content.rfind('<img src="', 0, h4_idx)
    if img_src_idx != -1:
        src_start = img_src_idx + len('<img src="')
        src_end = content.find('"', src_start)
        content = content[:src_start] + new_url + content[src_end:]

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed broken images.")
