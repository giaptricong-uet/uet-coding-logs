def sum_of_digits(n):
  sum=0
  a=n
  while a>0:
    sum=sum+(a%10)
    a=a//10
  return sum
n = int(input())
print(sum_of_digits(n))