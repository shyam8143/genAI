import numpy as np
a = np.array([1, 2, 3, 4, 5])          
print(a)          
  
# -> [1 2 3 4 5]
# a 1-D array from a list
# -> <class 'numpy.ndarray'>
b = np.array([[1, 2, 3], [4, 5, 6]])   # a 2-D array (a matrix: 2 rows, 3 cols)
print(b)
print(type(b))  
np.zeros(5)          
np.ones((2, 3))      
# -> [0. 0. 0. 0. 0.]      
# -> a 2x3 array of ones
np.arange(0, 10, 2)  # -> [0 2 4 6 8]           
np.linspace(0, 1, 5) # -> [0.   0.25 0.5  0.75 1.  ]  (5 evenly spaced values)
print(np.random.default_rng(42).integers(1, 7, 5) ) 
b = np.array([[1, 2, 3], [4, 5, 6]])
print(b.shape)   
# -> (2, 3)   (2 rows, 3 columns)
print(b.ndim)    
print(b.size)    
print(b.dtype)   
# -> 2        
# -> 6        
a = np.array([10, 20, 30, 40, 50])
print(a[0])      
# -> 10     
print(a[-1])     
print(a[1:4])    

# -> [20 30 40]   (slice: index 1 up to 4)
b = np.array([[1, 2, 3], [4, 5, 6]])
print(b[0, 1])   # -> 2      

print(b[:, 0])   # -> [1 4]  (all rows, column 0 -> a whole column!)
print(b[1, :])   # -> [4 5 6](row 1, all columns -> a whole row)


a=np.array([1,2,5,3,45])
print(a+2)
result = []
for x in [1, 2, 3, 4]:
    result.append(x * 2)
# NumPy way (fast, one line):
result = np.array([1, 2, 3, 4]) * 2

data = np.array([15, 22, 8, 19, 31, 12])
print(data.sum())    
# -> 107
print(data.mean())   
print(data.min())    
print(data.max())    
print(data.std())    
# -> 17.833...   (average)
# -> 8
# -> 31
# -> standard deviation (how spread out the data is)
print(np.median(data))  #

b = np.array([[1, 2, 3], [4, 5, 6]])
print(b.sum())         
# -> 21   (everything)
print(b.sum(axis=0))   
print(b.sum(axis=1))   
# -> [5 7 9]   (sum down each COLUMN)
# -> [ 6 15]   (sum across each ROW)
data = np.array([15, 22, 8, 19, 31, 12])
print(data > 20)          
print(data[data > 20])    
# -> [False  True False False  True False]
# -> [22 31]   (keep only values greater than 20)
a = np.arange(1, 13)          
b = a.reshape(3, 4)           
print(b)

print(b.reshape(-1))     
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
np.concatenate([x, y])        # -> [1 2 3 4 5 6]   (join end to end)
np.vstack([x, y])             # -> stack as rows:    [[1 2 3], [4 5 6]]
np.hstack([x, y])             # -> [1 2 3 4 5 6]     (horizontal join)
marks = np.array([85, 32, 67, 40, 25])
result = np.where(marks >= 40, "Pass", "Fail")
print(result)   # -> ['Pass' 'Fail' 'Pass' 'Pass' 'Fail']


rng = np.random.default_rng(42)     # 42 = the seed -> everyone gets the same numbers
rng.integers(1, 7, size=5)          # -> 5 dice rolls, e.g. [1 6 2 6 5]
rng.normal(loc=50, scale=10, size=5)# -> 5 values from a bell curve (mean 50, sd 10)
rng.choice(["A", "B", "C"], size=4) # -> random picks, e.g. ['B' 'A' 'C' 'A']
