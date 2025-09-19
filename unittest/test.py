from datetime import datetime
structured_data = []
structured_data.append({'text':'aaaa'})
structured_data.append({'text':'bbbb'})
texts = [item['text'] for item in structured_data]
print(texts)