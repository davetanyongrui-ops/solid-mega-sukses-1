import urllib.request
ids = [
    "1600585154340-be6161a56a0c", # furniture
    "1618220179428-22790b461013", # lighting
    "1503149779833-1eaadaa58ea0", # marble or stone architecture? 1503149779833-1eaadaa58ea0 is a common unsplash ID. Let's use 1600566752355-325b3060f065 (marble)
    "1600566752355-325b3060f065", 
    "1617300305786-fb19d45e4ab5", # fabric/upholstery
    "1594914101490-6715fbc746e5", 
]
for i in ids:
    url = f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w=400&q=80"
    try:
        req = urllib.request.Request(url, method='HEAD')
        resp = urllib.request.urlopen(req)
        print(f"{i}: {resp.status}")
    except Exception as e:
        print(f"{i}: Error - {e}")
