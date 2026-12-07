def hamming_distance(x, y):
  i=0 
  while x>0 or y>0:
    if (x%2)!=(y%2):
      i+=1
    x//=2
    y//=2
  return i
x, y = map(int, input().split())
print(hamming_distance(x, y))