a=(1,)
print(type(a))
A=(1,"yukti",45.88)
print(A)
B=()
print(type(B))
# immutable method
C=(22,44,55,67)
# C[0]=44

# count method
a=(1,4,4,1,4,4,4,5)
num=a.count(4)
print(num)

# index find
a=(1,23,45,67)
i=a.index(45)
print(i)
# dono number ko ek sath likhna
t1=(1,3,6)
t2=(3,6,9)
t3=t1+t2
print(t3)

# tuple ko repeat krna
t1=(1,2)
print(t1*3)

# item check krna ho
print(2 in t1)

t1=(1,45,342)
print(len(t1))