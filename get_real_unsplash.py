import subprocess
import json

queries = [
    "luxury hotel bed linen",
    "crystal wine glass",
    "professional chef knife",
    "fine dining tableware",
    "vineyard sunset",
    "whiskey oak cask",
    "specialty coffee beans",
    "craft cocktail bar"
]

results = {}
for q in queries:
    # URL encode the query
    q_encoded = q.replace(" ", "%20")
    cmd = f'curl -s -A "Mozilla/5.0" "https://unsplash.com/napi/search/photos?query={q_encoded}&per_page=1"'
    try:
        output = subprocess.check_output(cmd, shell=True).decode('utf-8')
        data = json.loads(output)
        if 'results' in data and len(data['results']) > 0:
            photo_id = data['results'][0]['id']
            results[q] = photo_id
            print(f"Got {q}: {photo_id}")
        else:
            print(f"No results for {q}")
    except Exception as e:
        print(f"Error for {q}: {e}")

print("Results:", results)
