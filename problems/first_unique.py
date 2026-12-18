def first_unique(text):
    from collections import Counter
    text = "".join(c.lower() for c in text if c.isalnum() or c.isspace()).split()
    word_map = Counter(text)
    
    for word in text:
        if word_map[word] == 1: return word
    
    return "-1"

print(first_unique("The cat! and the dog$ and the bird"))  #→ "cat"
print(first_unique("Go go GO!"))                         #→ "-1"
print(first_unique("Hello, world. Hello again!"))        #→ "world"
print(first_unique(""))                                  #→ "-1"