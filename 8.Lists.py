#Collection Data types
# list1 = [10,20,30,40,50]  
# fruits = ["apple","banana","mango"]
# list2 = [10.1,20.5,30.3,40.4,50.5]
# list3 = [True,False,True,True]
# list4 = [10,20.5,"hello",True,"False"] 
# print(list4)

# list1 = [10,20,30,40,50]  
# print(list1[1])
# print(list1[2])
# print(list1[3])
# print(list1[4])
# #by negaitve
# print(list1[-1])
# print(list1[-2])
# print(list1[-3])
# print(list1[-4])

#slicing         
# slc1 = ["Prabhas","Balayya","PSPK","BOB","Bhai"]
# print(slc1[:3])
# print(slc1[1:4])
# print(slc1[-3: ])

# list1 = [1,2,3,4,5,6]
# print(list1[1:5])

# kalkicast = ["prabhas","kamal h","Amitha Bachan","Deepika p","SSR"]
# kalkicast.append("Disha patani")
# print(kalkicast)
# list1 = [10,20,30,40,50]  
# list1.append("60")
# print(list1)

#kalkicast = ["prabhas","kamal h","Amitha Bachan","Deepika p","SSR"]
# kalkicast.insert(2,"Vijay D")
# print(kalkicast)

# fruits = ["apple","banana","mango"]
# fruits.insert(1,"Grapes")
# print(fruits)

# kalkicast = ["prabhas","kamal h","Amitha Bachan","Deepika p","SSR"]
# kalkicast.extend(["anudeep","mural takur","bujji"])
# print(kalkicast)

# fruits = ["apple","banana","mango"]
# fruits.extend(["pine apple","orange"])
# print(fruits)

# kalkicast = ["prabhas","kamal h","Vijay D","Amitha Bachan","Deepika p","SSR", 'Disha patani','anudeep', 'mural takur', 'bujji']
# kalkicast.insert(5,"bramanandham")
# print(kalkicast)

#Removing the elements in the list
# kalkicast = ["prabhas","kamal h","Vijay D","Amitha Bachan","Deepika p","SSR", 'Disha patani','anudeep', 'mural takur', 'bujji']
# kalkicast.remove("mural takur")
# print(kalkicast) #['prabhas', 'kamal h', 'Vijay D', 'Amitha Bachan', 'Deepika p', 'SSR', 'Disha patani', 'anudeep', 'bujji']

# fruits = ["apple","banana","mango"]
# fruits.remove("banana")
# print(fruits)

# kalkicast = ['prabhas', 'kamal h', 'Vijay D', 'Amitha Bachan', 'Deepika p', 'bramanandham', 'SSR', 'Disha patani', 'anudeep', 'mural takur', 'bujji']
# kalkicast.pop (6)
# print(kalkicast)

# kalkicast = ['prabhas', 'kamal h', 'Vijay D', 'Amitha Bachan', 'Deepika p', 'bramanandham', 'SSR', 'Disha patani', 'anudeep', 'mural takur', 'bujji']
# kalkicast.clear()
# print(kalkicast)

# #Changing the elements :
# kalkicast = ['prabhas', 'kamal h', 'Vijay D', 'Amitha Bachan', 'Deepika p', 'bramanandham', 'SSR', 'Disha patani', 'anudeep', 'mural takur', 'bujji']
# kalkicast[1] = "Sandeep R V "
# print(kalkicast)

#Mathematical Ooeration in lists
#concatenation
# a = [1,2]
# b = [3,4]
# c = a+b
# print(c)

# a = [1,2]
# n = int(input("Entre the n value: "))
# b = a * n
# print(b)

#searching
# a = [1,2,3,4]
# print(1 in a)
# print(9 in a)
# a = [2,4,6,8,10]
# print(3 not in a)

#checking
# a = [2,4,6,8,10]
# print(a.index(10))

# #count
# a = [2,4,6,8,8,10]
# cnt = 0
# print(a.count(8))
# for i in range(10):
#     if i == 8:
#         cnt = cnt + 1
# print(cnt)

#sort()
# st = [123,9,3,67,73,8,17,978]
# st.sort()
# print(st)

#reversing
# st = [123,9,3,67,73,8,17,978]
# st.reverse()
# print(st)

# st1 = [25,8,4,7,10]
# st1.sort(reverse=True)
# print(st1)

# #Copying the list: 
# frnd1 = ["A","B","D","A","D","B","B","C","C","A","A"]
# frnd2 = frnd1.copy()
# frnd2[2] = "B"
# print(frnd2)

#Built-in Function with loops:
# a = [123,9,3,67,73,8,17,978]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
# print(len(a))
# print(max(a))
# print(min(a))
# print(sum(a))

# #multiple values using input  data to the list : map()
# a = list(map(int,input("entre the multiple value: ").split()))
# print(a)

# b = input("entre the multiple value: ").split()

#Traversing a list:
#Accessing the elements using a ioop 
#using for loop 
# cars = ["thar","jagur","audi","bmw"]
# #index  0      1       2      3
# for car in range(0,4):
#     print("cars=",car) 

# # using index with for loop:
# a = len(cars)
# for i in range(0,a):
#     print("cars",i,cars[i])

#Adding elements using for loop:
# list1 = []?
# n = int(input("Entre the number of list value: "))
# for i in range(0,n):
#     a = input("Entre the list value: ")
#     list1.append(a)
# print(list1)

# a = []
# for i in range(5):
#     b = input("Entre the list items: ")
#     a.append(b)
# print(a)    

# list1 = []
# n = int(input("Entre the number of list value: "))
# for i in range(n):
#    # a = input("Entre the list value: ")
#     list1.append(i)
# print(list1)

# sum of list items = 10 20 30 40 50 
# list1 = [10,20,30,40,50]
# sum = 1
# for i in list1:
#     sum = sum*i  
# print(sum)

# #convert["p","y","t","h","o",""n] to python
# list1  = ["p","y","t","h","o","n"]
# word = ""
# for i in list1:
#     word = word +  i
# print(word)

# Find the maximum and minimum numbers from list without using max() and min()
# list1 = [7,18,12,31,45,17,10,23,229,227]
# list1.sort
# print(list1)
# print("Maximum of list : ",list1[9])
# print("Minimum of list : ",list1[0])

# Find the maximum and minimum numbers from list without using max() and min() , sort()
# list1 = [52,7,18,12,31,45,17,10,23,229,227]
# max1 = list1[0]
# min1 = list1[0]
# for num in list1:
#     if num > max1:
#         max1 = num 
#     if num < min1:
#         min1 = num
# print(max1)
# print(min1)

#searching for an element in a list
# Fruits = ["Mango","Apple","Grapes","Orange"]
# Searching_fruit = input("entre the name to be found: ")
# found = False
# for i in Fruits:
#     if Searching_fruit == i:
#         found = True

# if found:
#     print("Yes")
# else:
#     print("No")

# count even and odd numbers 
# numbers = [7,10,12,17,18,23,31,45,227,229]
# # o = 7
# # e = 3
# even_count = 0
# odd_count = 0
# for i in range(len(numbers)):
#     if numbers[i]%2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print("Numbres of even numbers are : ",even_count)
# print("Numbers of odd numbers are : ",odd_count)

# Reversing a ilst without reverse
# list1 = [7,10,12,17,18,23,31,45,227,229]
# l = len(list1)
# r_list = []
# for i in range(l-1,-1,-1):
#     r_list.append(list1[i])
# print(r_list)

# Removing all negative numbers using loop 
# numbers = [-56,-9,2,-8,-30,30,45,23,-19,72,-55,-18,7,0]
# positive_list = []
# for i in range(len(numbers)):
#     if numbers[i] >= 0:
#         positive_list.append(numbers[i])
# print(positive_list)

# multiply each element in the list
# numbers = [56,9,2,8,30,30,45,23,19,72,55,18,7,0]
# m = int(input("Entre the number to be multiplide: "))
# After_multiplication = []
# for i in numbers:
#     After_multiplication.append(i*m)
# print(After_multiplication)

# Write a program to find the average of all numbers in a list ?
# list1 = [2,1,4,5,6,8]
# l = len(list1)
# s = sum(list1)
# print("The average of all numbers are ",s/l)

# # count how many positive,negative,and zero in a list.
# numbers = [-7,10,12,-17,18,23,-31,45,-227,229,0]
# positve_count = 0
# negative_count = 0
# zero_count = 0
# for i in range(len(numbers)):
#     if numbers[i]  > 0:
#         positve_count +=1
#     elif numbers[i] < 0:
#         negative_count +=1
#     else :
#         zero_count +=1
# print("The no.of positive numbers are : ",positve_count)
# print("The no.of negative numbers are : ",negative_count)
# print("The no.of zero's are : ",zero_count)  
# # remove duplicate elements from a list.
# # write a programm to seprate even and odd number. 
# # take a list of names and print the longest name.








