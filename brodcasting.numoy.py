import numpy as np

price = np.array([100,200,300])
discount =10

final_price= price - (price * discount/100)

#print(final_price)

#handing non values

arr=np.array([1,3,np.inf,4,-np.inf,6])
cleaned_arr =np.nan_to_num(arr,posinf=200,neginf=-100)
print(cleaned_arr)