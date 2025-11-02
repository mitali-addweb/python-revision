import numpy as np

# a = np.array([1,2,3,4,5])
# np.save('mydata.npy',a)
# b = np.load('mydata.npy')
# print(b)

a = np.array([1,2,3,4,5])
np.savetxt('numbers.csv',a)
data = np.loadtxt('numbers.csv')
print(data)
