import glob

html_files = glob.glob('*.html')

for filepath in html_files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Replace the script tags with versioned ones
    content = content.replace('src="script.js"', 'src="script.js?v=2"')
    content = content.replace('src="translations.js"', 'src="translations.js?v=2"')
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Cache busted in all HTML files.")
