def uses_only(word, available):
  word = word.lower()
  available = available.lower()
  for i in word:
    if i not in  available:
      return False
  return True

def uses_all(word, required):
  word = word.lower()
  required = required.lower()
  for i in required:
    if i not in word:
      return False
  return True
      

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))