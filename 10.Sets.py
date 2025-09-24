# Sets:
# My_set = {element1,element2,element3}

# Indexig
# a = {1,2,3}
# print(a[1])#TypeError: 'set' object is not subscriptable 

# unique values:
# a = {1,2,3,1,2,3,3,2,1}
# print(a)

# Creating a set:
# s1 =  {4,7,8}
# s2 = {40,50.4,"Hello",True}


# empty set:
# s31 = {}
# s3 = set()
# print(type (s31))
# print(type (s3))

# Accessing sets:
# A = {"Apple","Orange","Banana","Grapes"}
# for fruits in A:
#    print(fruits)

#  Addind an element in sets:
# S = {12,18,20}
# S.add(46)
# S.update([56,78])
# print(S)

# # Deleting the elements in sets:
# S = {12,18,20,25,34,29,25}
# S.remove(25)
# print(S)

# discard(): 
# S = {12,18,20,25,34,29,25}
# S.discard(26)
# print(S)

# pop():
# S = {12,18,20,25,34,29,25}
# S.pop()
# print(S)

# Clear():
# S = {12,18,20,25,34,29,25}
# S.clear()
# print(S)

# Mathematyical Operations in set:
# Union ("|"):
# A = {1,2,3}
# B = {4,5,6}
# print(A|B)

# Intersection "n" = "&" :
# A = {1,2,3,4}
# B = {4,3,4,4,5,6}
# print(A & B)

# Difference "-" = "-"
# A = {1,2,3,4} 
# B = {3,4,5,6}
# print(A - B)
# print(B - A)

# Symmetric difference "^":
# A = {1,2,3,4}
# B = {4,3,4,4,5,6}
# print(A ^ B)

# Mathematical  perators using functions:
# Union
# A = {1,2,3,4}
# B = {3,4,5,6}
# print(A.union(B))#{1, 2, 3, 4, 5, 6}
# # Intersection 
# print(A.intersection(B))#{3, 4}
# # Difference
# print(A.difference(B)) #{1, 2}
# # symmetric difference
# print(A.symmetric_difference(B)) #{1, 2, 5, 6}

# len():
# S = {10,15,82,96,22}
# print(len(S))

# # Max():
# S = {10,15,82,96,22}
# print(max(S))

# # Min():
# S = {10,15,82,96,22}
# print(min(S))

# # sum():
# S = {10,15,82,96,22}
# print(sum(S))

# # sort
# S = {10,15,82,96,22}
# S.sort()
# print(S) #AttributeError: 'set' object has no attribute 'sort'