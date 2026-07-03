queries=(
    "bespoke+furniture"
    "luxury+chandelier"
    "marble+architecture"
    "upholstery+fabric"
    "luxury+hotel+bed"
    "crystal+wine+glass"
    "professional+chef+knife"
    "fine+dining+tableware"
    "vineyard+sunset"
    "whiskey+oak+cask"
    "specialty+coffee+beans"
    "craft+cocktail+bar"
)
for q in "${queries[@]}"; do
    id=$(curl -s -A "Mozilla/5.0" "https://unsplash.com/napi/search/photos?query=$q&per_page=1" | grep -o '"id":"[^"]*"' | head -n 1 | cut -d'"' -f4)
    echo "$q: $id"
    sleep 1
done
