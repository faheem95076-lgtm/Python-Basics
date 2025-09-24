# coordinates = ("x","y")
# my_tuple = (10,20,30)
# print(my_tuple)
# print(type(my_tuple))

# # creating a tuple 
# # Empty tuple
# Et = ()
# # tuple with numbers :
# N = (1,2,3,4,5,6)
# # Tuple with strigs:
# S = ("A","B","C","D")
# # Tuples with mixed datatypes
# M = (24,3.14,"A","c",True,"False")
# # Tuple with single element
# a = 10
# print(type(a))
# b = [10]
# print(type(b))
# c = (10,)
# print(type(c))

# Accessing Elements:
# Tuple uses index values to access an element
# A = (10,20,30,40)
# print(A[0]) #10
# print(A[1]) #20
# print(A[2]) #30
# print(A[3]) #40
# print(A[-1]) # 40
# print(A[-2]) #30
# print(A[-3]) #20
# print(A[-4]) #10

# # Slicing the tuple:
# A = (10,20,30,40)
# print(A[1:3])
# print(A[ :2])
# print(A[-3:-1])

# #  Changing the values
#A = (10,20,30,40)
# A[1] = 50
# print(A)#TypeError: 'tuple' object does not support item assignment

# Append():
# A = (10,20,30,40)
# A.append(50)
# print(A) #AttributeError: 'tuple' object has no attribute 'append'

# # Length :
# A = (10,20,30,40)
# print(len(A))

# # max:
# A = (10,20,30,40)
# print(max(A))

# # min:
# A = (10,20,30,40)
# print(min(A)) 

# # sum
# A = (10,20,30,40)
# print(sum(A))

# # concatination
# A = (10,20,30,40)
# B = (50,60,70,80)
# C = A+B
# print(C)

# # Repetation
# A = (10,20,30,40)
# n = int(input("entre the n value: "))
# b = A*n
# print(b)

# # Searching and checking
# A = (10,20,30,40)
# print(20 in A)
# print(60 in A)  
# print(20 not in A)

# # index():
# A = (10,20,30,40)
# print(A.index(30))
# print(A.index(10))

# # Count
# A = (10,20,30,40,40)
# print(A.count(40))

# searching a element in tuple :
# fruits  = ("mango","apple","orange","grapes")
# searching_fruit = input("entre the fruit name to be found: ")
# found = False
# for i in fruits:
#     if searching_fruit == i:
#         found = True
# if found:
#     print("yes")
# else :
#     print("no")
# print(type(fruits))

# Nested Tuple:
# T = (10,(20,30),(40,50))
# print(T[2][0])