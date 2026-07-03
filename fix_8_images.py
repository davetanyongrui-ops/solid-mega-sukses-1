html_file = 'partners.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

mapping = {
    "LinenArt textiles": "./luxury_linens.jpg",
    "Crystalis Bohemia": "https://images.unsplash.com/photo-1600585154084-4e5fe7c39198?auto=format&fit=crop&w=400&q=80",
    "Taku Steel Works": "https://images.unsplash.com/photo-1584568694244-14fbdf83bd30?auto=format&fit=crop&w=400&q=80",
    "Ceramica D'Italia": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=400&q=80",
    "Château Beaumont": "https://images.unsplash.com/photo-1595078475328-1ab05d0a6a0e?auto=format&fit=crop&w=400&q=80",
    "Highland Malt Distillery": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?auto=format&fit=crop&w=400&q=80",
    "Kopi Nusantara": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=400&q=80",
    "Spirits Collective": "https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=400&q=80"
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
