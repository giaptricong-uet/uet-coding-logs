def is_perfect_number(x):
  sum=0
  i=1
  while i<x:
    if x%i==0:
      sum+=i
    i+=1
  if sum==x:
    return True
  else:
    return False
x = int(input())
print(is_perfect_number(x))