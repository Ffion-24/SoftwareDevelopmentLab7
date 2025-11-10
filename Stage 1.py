word = input("What is you favourite word?")
print(word.upper())
print(word.lower())
print(word.capitalize())
print(word.swapcase())
print(word[::-1])
print(len(word))
if 'a' in word:
    print(f"'a' is present in '{word}' .")
else:
    print(f"'a' is not present in '{word}' .")