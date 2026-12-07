def so_nguyen_to(n):
  if n<2:
    return False
  else:
    i=2 
    while i<n:
      if n%i==0:        
        return False
      i+=1
    return True
n=int(input())
print(so_nguyen_to(n))
