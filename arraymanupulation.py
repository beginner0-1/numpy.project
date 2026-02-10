import numpy as np 

#insert in one-dimentioal
arr = np.array([20,30,40,50,60,])
newarray =np.insert(arr,2,10,axis=0)
print(newarray)

#insertion in 2-dimentional
arr2 =np.array([[1,2],[3,4]])
newarr2=np.insert(arr2,0,[6,7],)
print(newarrr2)

#append 
newarr=np.append(arr,[80,90])
print(newarr)

#concetenation of array

arr1=np.array([1,2,3])
arr2 =np.array([4,5,6])

new_arr=np.concatenate((arr1,arr2))
print(new_arr)

#delete
new_arrg=np.delete(arr, 0)
print(new_arrg)

#adding vertcally 
print(np.vstack((arr1,arr2)))

#horizontally
print(np.hstack((arr1,arr2)))
