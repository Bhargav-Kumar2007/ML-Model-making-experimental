import numpy as np
def gini_impurity(y):
   classes, counts = np.unique(y, return_counts=True)
   probs = counts / counts.sum()
   return 1 - np.sum(probs ** 2)

class tree:
   def __init__(self, left, right, cond, feat):
      self.left=left
      self.right=right
      self.cond=cond
      self.feat=feat

def formtree(Tree:tree,mat,lst):
   best_gain=1
   best_thresh=0
   feat=0
   for i in lst:
      temp=mat[mat[:, i].argsort()]
      temp_gain=1
      temp_thresh=0
      for j in range(len(mat)-1):
         