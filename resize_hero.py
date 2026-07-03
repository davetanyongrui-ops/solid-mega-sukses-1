import glob

files = ["about.html", "divisions.html", "partners.html", "contact.html"]

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    content = content.replace('min-h-[40vh]', 'min-h-[60vh]')
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Hero sizes increased.")
