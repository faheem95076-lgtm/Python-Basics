# # calling function:
# def greet(name,branch):
#     print("Hello World",name,branch)
# greet("Faheem","CSM")
# # passing parameters and arguments:
# def greet(name):
#     print("Hello",name)
# greet("Faheem")

# # same task without  function
# name = "Faheem"
# print("Hello",name)

# # Types of function arguments
# # A.Positional Arguments:
# def greet(name,rollno):
#     print("Hello",name,"your rollno is",rollno)
# greet("Faheem","J9")
# # B.Keyword aruguments :
# def greet(rollno,name):
#     print("Hello",name,"your rollno is",rollno)
# greet(name="Faheem",rollno="J9")

# # Default Argument:
# def greet (name="student"):
#     print ("Hello ",name)
# greet()
# greet(name="Faheem")

# # D.Varible - Length Arguments:
# # 1. *args:(Varible_Length Arguments)
# def sum1(*List1):
#     sum2 = 0
#     for i in range(len(List1)):
#         sum2 = sum2 + List1[i]
#     print(sum2)
#     print(type(List1))
# sum1(10,20,30,40,50)

# # 2.**kwargs:(keyword varible)
# def details(**info):
#     for i,j in info.items():
#         print(i,"=",j)
# details(name="Faheem",Rollno="J9",Branch="CSM")

# def details(**info):
#     for k,l in info.items():
#         print(k,"=",l)
# details(College="MRCET",Place="Maismmaguda")

# # Scope of the varible:
# # example 1
# # x = 10
# # def var1():
# #     y = 5
# #     print("inside var1 function",x,y)
# # var1()    
# # def var2():
# #     print("inside var2 funcions",x,y)
# # var2()

# # print("outside function",x,y)
# # example2
# x = 10
# def var1():
#     y = 5
#     print("inside var1 function",x,y)
# var1()    
# def var2():
#     print("inside var2 funcions",x,)
# var2()

# print("outside function",x,)

# # Lamba functions:
# # normal function
# def sqe(a):
#     print(a*a)
# sqe(5)
# # lambda function 
# squ = lambda a:a*a
# print(squ(5))