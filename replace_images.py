import re

html_file = 'partners.html'
with open(html_file, 'r') as f:
    content = f.read()

mapping = {
    "Milano Craftworks": "https://loremflickr.com/cache/resized/65535_53631075793_ede14a6b4d_c_800_450_nofilter.jpg",
    "Nordic Luxe Lighting": "https://loremflickr.com/cache/resized/65535_54400052138_f249e1bfa3_c_800_450_nofilter.jpg",
    "Carrara Stone Co.": "https://loremflickr.com/cache/resized/65535_54543600939_f6125b310e_c_800_450_nofilter.jpg",
    "Textura Fabrics": "https://loremflickr.com/cache/resized/65535_52018922175_15585cd312_h_800_450_nofilter.jpg",
    "LinenArt textiles": "https://loremflickr.com/cache/resized/65535_52524156222_7334dfc6ac_c_800_450_nofilter.jpg",
    "Crystalis Bohemia": "https://loremflickr.com/cache/resized/65535_50192271272_553f14f16b_c_800_450_nofilter.jpg",
    "Taku Steel Works": "https://loremflickr.com/cache/resized/65535_53675006824_84acd83613_c_800_450_nofilter.jpg",
    "Ceramica D'Italia": "https://loremflickr.com/cache/resized/65535_54504782142_dc3927feb2_b_800_450_nofilter.jpg",
    "Château Beaumont": "https://loremflickr.com/cache/resized/65535_54243889774_6d278042a5_c_800_450_nofilter.jpg",
    "Highland Malt Distillery": "https://loremflickr.com/cache/resized/65535_52252579299_13a6f007b1_h_800_450_nofilter.jpg",
    "Kopi Nusantara": "https://loremflickr.com/cache/resized/65535_54521686817_3090e31623_c_800_450_nofilter.jpg",
    "Spirits Collective": "https://loremflickr.com/cache/resized/65535_54590840960_ef7b7b0175_h_800_450_nofilter.jpg"
}

for name, new_url in mapping.items():
    # The structure is roughly:
    # <img src="..." alt="..." class="...">
    # <div class="...">
    # <h4 class="...">Name</h4>
    # 
    # Let's match the block around the h4 name and extract the img src
    
    # We find the h4 tag containing the name
    pattern = r'(<img src=")([^"]+)(".*?<h4[^>]*>\s*' + re.escape(name) + r'\s*</h4>)'
    
    # Check if this matches
    content = re.sub(pattern, r'\g<1>' + new_url + r'\g<3>', content, flags=re.DOTALL)

with open(html_file, 'w') as f:
    f.write(content)

print("Images replaced.")
