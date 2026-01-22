import numpy as np
x=np.array([[1,2,3,4],[2,3,4,5],[3,4,5,6],[4,5,6,7],[5,6,7,8]])
y=np.array([x[0],x[-1]])
print(y,y[y[:, 1].argsort()])
y=np.transpose(y)
print(y)