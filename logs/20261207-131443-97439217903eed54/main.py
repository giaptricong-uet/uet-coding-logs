def factorial(n):
  if n<0:
    return "loi"
  elif n==0:
    return 1
  else:
    i=1
    tich=1
    while i<=n:
      tich=tich*i
      i+=1  
    return tich
n = int(input())
print(factorial(n))