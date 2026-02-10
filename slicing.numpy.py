#indexing arrray 

import numpy as np

arr = np.array([10,20,30,40,50])

print(arr[0])

#slicing array 
#syntax array[start:stop:step]


age = np.array([22,34,45,56,78])
print(arr[1:3])
print(arr[::2])

#for reversing an array 
print(age[::-1])


# fancy indexing
#it will print the value of the given index
print(age[[1,2,3]])

print(age[age > 18])