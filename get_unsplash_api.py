import urllib.request
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

queries = {
    "Milano Craftworks": "woodworking furniture",
    "Nordic Luxe Lighting": "luxury chandelier",
    "Carrara Stone Co.": "marble stone architecture",
    "Textura Fabrics": "luxury upholstery fabric",
    "LinenArt textiles": "luxury hotel bed linen",
    "Crystalis Bohemia": "crystal wine glass",
    "Taku Steel Works": "professional chef knife",
    "Ceramica D'Italia": "fine dining tableware plate",
    "Château Beaumont": "vineyard sunset",
    "Highland Malt Distillery": "whiskey oak cask",
    "Kopi Nusantara": "specialty coffee beans",
    "Spirits Collective": "craft cocktail bar"
}

results = {}
for name, q in queries.items():
    url = f"https://unsplash.com/napi/search/photos?query={urllib.parse.quote(q)}&per_page=1"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        response = urllib.request.urlopen(req, context=ctx).read().decode('utf-8')
        data = json.loads(response)
        if data['results']:
            photo_id = data['results'][0]['id']
            results[name] = photo_id
            print(f"Got {name}: {photo_id}")
        else:
            print(f"No results for {name}")
    except Exception as e:
        print(f"Error for {name}: {e}")

# Save to a json file
with open('unsplash_ids.json', 'w') as f:
    json.dump(results, f)
