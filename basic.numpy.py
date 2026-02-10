import numpy as np

age = np.array([20,30,40,55,60])
average =np.mean(age)
print(average)

#changing data types 
arr =np.array([1.2 ,2.5,3.8])
int_arr =arr.astype(int)
print (int_arr)
print(int_arr.dtype)

#arthematic operations in numpy

arrr =np.array([1,2,3])
print(arrr + 5)
print(arrr * 2)

# some functions of numpy 
students =np.array([10,20,30,40,50])
print(np.sum(students))
print(np.mean(students))
print(np.min(students))
print(np.max(students))
print(np.std(students))
print(np.var(students))
