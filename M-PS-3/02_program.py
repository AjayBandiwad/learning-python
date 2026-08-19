letter = '''
Dear <|name|>,
You are selected!
Date: <|date|>'''

print(letter.replace("<|name|>", "Ajay").replace("<|date|>", "2026-08-26"))