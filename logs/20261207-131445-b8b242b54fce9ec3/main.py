def is_isomorphic(a, b):
  if len(a)!=len(b):
    return False
  map_a_to_b={}
  map_b_to_a={}
  for i, j in zip(a, b):
    if i in map_a_to_b:
      if map_a_to_b[i]!=j:
        return False
    else:
      map_a_to_b[i]=j
    if j in map_b_to_a:
      if map_b_to_a[j] != i:
        return False
    else:
      map_b_to_a[j]=i
  return True
a, b = input().split()
print(is_isomorphic(a, b))