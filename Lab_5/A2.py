import re
text = "He jests at scars. That never felt a wound!   Hello, friend!  Are you OK?"
sentences = re.split(r'(?<=[.?!]) ', text)
sentences = [s.strip() for s in sentences if s.strip()]
for s in sentences:
    print(s)
print("Предложений в тексте:", len(sentences))