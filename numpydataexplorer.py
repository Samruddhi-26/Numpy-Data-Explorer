#importing numpy
import numpy as np

#Array Creation
arr1=np.array([1,2,3,4,5])
arr2=np.array([[1,2,3],[4,5,6]])
print("1D Array:",arr1)
print("2D Array:",arr2)

# indexing and slicing
print("First element:",arr1[0])
print("Last two element:",arr1[3:])
print("Element at two 1 col 2:",arr2[1,2])

# mathmatical operation
print("Addition:",arr1+10)
print("multiplication:",arr1*2)
print("Squar root:",np.sqrt(arr1))

#Axis wise operations
print("Row-wise sum:",np.sum(arr2,axis=1))
print("Column-wise-sum:",np.sum(arr2,axis=0))

#Statistical Operation
print("Mean:",np.mean(arr1))
print("Median:",np.median(arr1))
print("standard Derivation:",np.std(arr1))

#Reshaping Arrays 
reshaped=arr1.reshape(5,1)
print("Reshaped Array:\n",reshaped)

#Broadcasting
matrix=np.array([[1,2,3],[4,5,6]])
result=matrix+np.array([10,20,30])
print("Broadcasting Result:\n",result)

#Save and Load Array
np.save("my_array.npy",arr1)
loaded_array=np.load("my_array.npy")
print("Loaded Array:",loaded_array)

#performance comparision
import time
python_list = list(range(1000000))
numpy_array = np.arange(1000000)

start = time.time()
[x * 2 for x in python_list]
print("Python List Time:", time.time() - start)

start = time.time()
numpy_array * 2
print("NumPy Array Time:", time.time() - start)
                    