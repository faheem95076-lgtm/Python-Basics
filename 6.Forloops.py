# loop in  program
# for varible in sequence: 
#   code block  
# range(start value(0), end value) 
for i in range(1,6,1): 
    print(i) 

#print the numbers from 9 to 27 
for i in range(9,28,1):       
    print(i)       
       
#using default value print the numbers upto 15       
for i in range(0,16):       
    print(i)             
       
#10,9,8,......1
for i in range(10,1,-1):
    print(i)

#print the even numbrers from 0 to 20  
for i in range(0,21,2):
    print(i)

#print the odd numbers 
for i in range(1,20,2):              
    print(i)

#print square of a number upto 6
for i in range(6):
    print("square of ",i,i*i)

fruits = ["apple","mango","banana"]
for fruit in fruits:
    print(fruits)

fruits = "apple"
for i in fruits:
    print(i)

#5 table
for i in range(1,10):
    print(i*5)

#7 table 
for i in range(1,10):
     print("7 x",i,"=",i*7)

#factroial
sum = 1
for i in range(1,26):
    sum = sum * i
print(sum)    

# sum of 1 to 25
sum = 0
for i in range(1,26):
    sum = sum+i
print(sum)


for i in range(1,10):
    print(i)
    if i == 5:
        pass

a = 555
for i in range(1,10):
    if i%2 == 0:
        pass
    else:
        print(i)

a = 123
for i in range(1,20):
    if i%2 != 0:
        pass
    else:
        print(i)
