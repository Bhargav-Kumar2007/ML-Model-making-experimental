import numpy as np
import csv

data = []
inpdt=input("Enter csv data file with extension:")
with open(f'{inpdt}',newline='') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        data.append([float(x) for x in row])
arr = np.array(data)
X=arr[:,:-1]
y=arr[:,-1]
vars=len(X[0])
print("Number of variables:",len(X[0]))
l=[]
def perm(n, degree):
    lst = [(i,) for i in range(n)]
    result = lst.copy()

    for deg in range(2, degree+1):
        new = []
        for t in result:
            if len(t) == deg - 1:
                for j in range(n):
                    new.append(tuple(sorted(t + (j,))))
        result.extend(new)
    return sorted(set(result), key=lambda x:(len(x), x))

degree=int(input("Enter degree:"))
l=perm(vars, degree)
def xmatrixgen(X,l):
    lst=[]
    for k in X:
        temp=[1]
        for i in l:
            var=1
            for j in i:
                var*=k[j]
            temp.append(var)
        lst.append(temp)
    while len(lst)<len(lst[0]):
        lst+=lst
    return np.array(lst)
modx=xmatrixgen(X,l)
modxt=np.transpose(modx)
beta=np.linalg.inv(modxt@modx)@(modxt@y)
fn=input("Enter Model name:")
with open(f"{fn}.py","w") as f:
    f.write(f"import numpy as np\nvar=[]\nfor i in range({vars}):\n\tprint('Enter var',i+1,': ',end='')\n\tvar.append(float(input()))\nx={l}\ny={list(beta)}\nsum=y[0]\nfor i in range(len(x)):\n\ttemp=1\n\tfor j in x[i]:\n\t\ttemp*=var[j]\n\tsum+=y[i+1]*temp\nprint(sum)")    