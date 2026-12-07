def fib(n):
  a=0
  b=1
  i=2
  fib=0
  if n==0:
    return 0
  elif n==1:
    return 1
  else:
    while i<=n:
      fib=a+b
      a=b
      b=fib
      i+=1
    return fib
n = int(input())
print(fib(n))