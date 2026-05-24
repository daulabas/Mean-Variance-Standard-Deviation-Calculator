import matplotlib.pyplot as plt
import numpy as np
def calculate(listik):
 print(len(listik))
 if len(listik) != 9:
    raise ValueError('List must contain nine numbers.')
 a = np.array(listik)
 a = a.reshape(3,3)
 dict1 = {}
 dict1['mean'] = [np.mean(a,axis = 0).tolist(),np.mean(a,axis = 1).tolist(),np.mean(a.flatten().tolist())]
 dict1['variance'] = [np.var(a,axis = 0).tolist(),np.var(a,axis = 1).tolist(),np.var(a.flatten()).tolist()]
 dict1['standard deviation'] = [np.std(a,axis = 0).tolist(),np.std(a,axis = 1).tolist(),np.std(a.flatten()).tolist()]
 dict1['max'] = [np.max(a,axis = 0).tolist(),np.max(a,axis = 1).tolist(),np.max(a.flatten()).tolist()]
 dict1['min'] = [np.min(a,axis = 0).tolist(),np.min(a,axis = 1).tolist(),np.min(a.flatten()).tolist()]
 dict1['sum'] = [np.sum(a,axis = 0).tolist(),np.sum(a,axis = 1).tolist(), np.sum(a.flatten()).tolist()]
 return(dict1)
