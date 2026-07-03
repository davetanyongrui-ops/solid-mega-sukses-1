html_file = 'partners.html'
with open(html_file, 'r', encoding='utf-8') as f:
    content = f.read()

mapping = {
    "Milano Craftworks": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=400&q=80",
    "Nordic Luxe Lighting": "https://images.unsplash.com/photo-1618220179428-22790b461013?auto=format&fit=crop&w=400&q=80",
    "Carrara Stone Co.": "https://images.unsplash.com/photo-1600566752355-325b3060f065?auto=format&fit=crop&w=400&q=80",
    "Textura Fabrics": "https://images.unsplash.com/photo-1617300305786-fb19d45e4ab5?auto=format&fit=crop&w=400&q=80"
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

print("Fixed first 4 items.")
