word = "      Hello World    "
removed = word.strip()
print (removed)
removed2 = word.lstrip()
print(removed2)
removed3 = word.rstrip()
print(removed3)
new_text = word.replace("Hello" , "Bye")
print(new_text)
fruits = ["apple", "kiwi", "bannana", "kiwi", "orange", "kiwi"]
kiwi_count = fruits.count("kiwi")
print(f"'kiwi' appears {kiwi_count} times")
text = "Hello Bob"
print(text.startswith("Hello"))
print(text.startswith("Bob"))
print(text.endswith("Hello"))
print(text.endswith("Bob"))