urls=(
    "https://loremflickr.com/800/450/furniture,woodwork?lock=1"
    "https://loremflickr.com/800/450/chandelier,luxury?lock=1"
    "https://loremflickr.com/800/450/marble,architecture?lock=1"
    "https://loremflickr.com/800/450/upholstery,fabric?lock=1"
    "https://loremflickr.com/800/450/linen,hotel?lock=1"
    "https://loremflickr.com/800/450/crystal,glassware?lock=1"
    "https://loremflickr.com/800/450/chef,knife?lock=1"
    "https://loremflickr.com/800/450/tableware,plate?lock=1"
    "https://loremflickr.com/800/450/vineyard,sunset?lock=1"
    "https://loremflickr.com/800/450/whiskey,cask?lock=1"
    "https://loremflickr.com/800/450/coffee,beans?lock=1"
    "https://loremflickr.com/800/450/cocktail,bar?lock=1"
)
for u in "${urls[@]}"; do
    final=$(curl -Ls -o /dev/null -w %{url_effective} "$u")
    echo "$u -> $final"
done
