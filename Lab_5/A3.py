t1 = "New York City"
t2 = "Yanka Kupala State University of Grodno"
def abb(text):
    words = text.split()
    res = ""
    for word in words:
        if len(word) >= 3:
            res = res + word[0].upper()
    return res
print(t1)
print(abb(t1))
print()
print(t2)
print(abb(t2))