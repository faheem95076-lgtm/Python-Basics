# # import array as arry as module
import array as arr

# # Creating an array 
Numbers = arr.array('i',[1,2,3,4,5])
# print(type(Numbers))
# print(Numbers)

# Accessing Array Elements
print(Numbers[0]) # 1
print(Numbers[3]) #4
print(Numbers[-1]) #5

# Adding An Element in Array 
# append():
Numbers.append(7)
print(Numbers)
# insert():
Numbers.insert(2,6)
print(Numbers)
# extend()
Numbers.extend([8,9])
print(Numbers)

# deleting an element:
# remove
Numbers.remove(9)
print(Numbers)

# pop:
Numbers.pop(7)
print(Numbers)

# Looping through Arrays:
Numbers[0] = 10
print(Numbers)

# Basic Operations on Arrays:
# len()
print(len(Numbers))
# max()
print(max(Numbers))
# min()
print(min(Numbers))
# sum()
print(sum(Numbers))