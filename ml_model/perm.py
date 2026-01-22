n=5
l=[]
vars=4
def perm1(n,lst=None,deg=0):
    if not lst:
        return [(i,) for i in range(n)]
    else:
        temp=[]
        for i in lst:
            if len(i)==deg:
               for j in range(n):
                  temp.append(tuple(sorted(i+(j,))))
        return lst+temp
 
def perm(n,lst=None):
    if not lst:
        return [(i,) for i in range(n)]
    else:
        temp=[]
        for i in lst:
            for j in range(n):
                temp.append(tuple(sorted(i+(j,))))
        return lst+temp
degree=int(input("Enter degree:"))
l2=[]
l=[]
for i in range(degree):
    l2=perm1(vars,l2,i)
    l=perm(vars,l)
l=tuple(set(l))
l2=tuple(set(l2))
print(l)
print(l2)
print(l==l2)
print(len(l))
print(len(l2))