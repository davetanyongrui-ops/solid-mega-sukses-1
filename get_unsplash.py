import urllib.request
import re

queries = [
    "woodworking-furniture",
    "chandelier-lighting",
    "marble-stone",
    "upholstery-fabric",
    "luxury-linen-bed",
    "crystal-glassware",
    "chef-knife",
    "fine-dining-tableware",
    "vineyard-sunset",
    "whiskey-cask",
    "coffee-beans",
    "craft-cocktail"
]

results = []
for q in queries:
    url = f"https://unsplash.com/s/photos/{q}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        html = urllib.request.urlopen(req).read().decode('utf-8')
        # Find photo IDs
        match = re.search(r'href="/photos/.*?-(.*?)"', html)
        if match:
            photo_id = match.group(1)
            results.append((q, photo_id))
            print(f"Found {q}: {photo_id}")
        else:
            print(f"No match for {q}")
    except Exception as e:
        print(f"Error for {q}: {e}")

