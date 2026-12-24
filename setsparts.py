e=set()
s={1,4,5,5,567,87,98}
print(s)
s.add(566)
print(len(s))
s.remove(5)
print(s)

#   union and intersection
s1={1,34,6,78}
s2={1,34,9,5,78}
print(s1.union(s2))
print(s1.intersection(s2))