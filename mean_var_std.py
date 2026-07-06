import numpy as np
def calculate(lst):
  
  if len(lst) != 9:
    raise ValueError("List must contain nine numbers.")
  matrix= np.array(lst).reshape(3,3)
  col_mean= matrix.mean(axis=0).tolist()
  row_mean = matrix.mean(axis=1).tolist()
  flat_mean = matrix.mean(axis=None).tolist()
  col_var =matrix.var(axis=0).tolist()
  row_var = matrix.var(axis=1).tolist()
  flat_var = matrix.var(axis=None).tolist()
  col_std = matrix.std(axis=0).tolist()
  row_std = matrix.std(axis=1).tolist()
  flat_std = matrix.std(axis=None).tolist() 
  col_max= matrix.max(axis=0).tolist()
  row_max= matrix.max(axis=1).tolist()
  flat_max= matrix.max(axis=None).tolist()
  col_min= matrix.min(axis=0).tolist()
  row_min= matrix.min(axis=1).tolist()
  flat_min= matrix.min(axis=None).tolist()
  col_sum = matrix.sum(axis=0).tolist()
  row_sum = matrix.sum(axis=1).tolist()
  flat_sum = matrix.sum(axis=None).tolist()
  result= {"mean" :[col_mean, row_mean, flat_mean],
           "variance" :[col_var,row_var,flat_var] ,
           "standard deviation" : [col_std,row_std,flat_std],
           "max" : [col_max, row_max,flat_max],
           "min" :[col_min,row_min,flat_min],
           "sum" : [col_sum,row_sum,flat_sum]
           
           }
  return result
calculate([0,1,2,3,4,5,6,7,8])
