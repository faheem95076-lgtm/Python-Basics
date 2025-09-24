# Dictionary
# My_dict = {
#     "key1":"value1",
#     "key2":"value2",
#     "key3":"value3",
#     "key4":"value4"
# }
# print(My_dict)

# My_dict = {
#     1:"value1",
#     10.2:"value2",
#     "key3":"value3",
#     "key4":"value4"
# }
# print(My_dict)

# Creating Dictinary:
# Normal Dictionary:
# BioData = {
#     "Name":"Faheem",
#     "Roll.No":"6J9",
#     "Branch":"CSE AIML",
#     "Place":"Maisammaguda"
# }
# print(BioData)

# Dicionary Using Constructor
# Biodata1 = dict (Name = "Faheem",Roll_No = "6J9",Branch = "CSE AIML",Place = "Maisammaguda")
# print(Biodata1)

# Empty Dictionary
# E_D = {}
# print(type(E_D))

# Accessing Dictionary:
# BioData = {
#     "Name":"Faheem",
#     "Roll.No":"6J9",
#     "Branch":"CSE AIML",
#     "Place":"Maisammaguda"
# }
# # Using square bracket
# print(BioData["Name"])
# print(BioData["Roll.No"])
# print(BioData["Branch"])
# print(BioData["Place"])
# # print(BioData["Age"])

# # Using get()method
# print(BioData.get("Name"))
# print(BioData.get("Roll.No"))
# print(BioData.get("Branch"))
# print(BioData.get("Place"))
# print(BioData.get("Age"))

# # Adding and updating:
# BioData = {
#     "Name":"Faheem",
#     "Roll.No":"6J9",
#     "Branch":"CSE AIML",
#     "Place":"Maisammaguda"
# }
# BioData["age"] = 24  #Adding the new key and values
# print(BioData)
# BioData["Place"] = "Hyderabad"#changing or uodating the exsisted key's value.
# print(BioData)

# BioData = {
#     "Name":"SaiRam",
#     "Roll.No":"F9",
#     "Branch":"CSE AIML",
#     "Place":"Charminar",
#     "Role":"Charminar_model"
# }
# # pop():Removes the key value
# BioData.pop("Roll_No")
# print(BioData)
# # popitem(): Removes the last inserted item from the dictionary 
# BioData.popitem()
# print(BioData)
# # del(delete): Deletes the key from dictionary. 
# del BioData["Branch"]
# print(BioData)
# # clear(): Ermoves every item from the dictionary.
# BioData.clear()
# print(BioData)

# Dictionary methods:
# BioData = {
#     "Name":"SaiRam",
#     "Roll.No":"F9",
#     "Branch":"CSE AIML",
#     "Place":"Charminar",
#     "Role":"Charminar_model"
# }
# # keys():
# print(BioData.keys())
# print(BioData.values())
# print(BioData.items())

# # updating update():
# BioData.update({"Role":"web developer","place":"Hyderabad"})
# print(BioData)

# Loops for Dictonary
# BioData = {
#     "Name":"SaiRam",
#     "Roll.No":"F9",
#     "Branch":"CSE AIML",
#     "Place":"Charminar",
#     "Role":"Charminar_model"
# }
# for i in BioData.keys():
#     print(i)
# for i in BioData.values():
#     print(i)
# for i in BioData.items():
#     print(i)

# Nested Tuple:
# T = (10,(20,30),(40,50))
# print(T[2][0])

# Nested Dictionary
# students = {
#     "S1":{"Name":"Nandhan","ROLLNO":"J9"},
#     "S2":{"Name":"Anurag","ROLLNO":"C9"},
#     "S3":{"Name":"Mani","ROLLNO":"L8"}
# }
# print(students["S1"]["Name"])
# print(students["S2"]["Name"])
# print(students["S3"]["Name"])