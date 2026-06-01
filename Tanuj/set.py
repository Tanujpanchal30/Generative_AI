a={1,2,3,4}
b={3,4,5,6}

a.add(7)
print(a)


a.update(b)
print(a)

a.discard(7)
print(a)

a.pop()
print(a)

c=a.union(b)
print(c)

z=a.intersection(b)
print(z)

d=a.difference(b)
print(d)

s=a.symmetric_difference(b)
print(s)

i=a.issubset(b)
print(i)

sup=a.issuperset(b)
print(sup)

