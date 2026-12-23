# info = {
#     "value": 3,
#     "name": "Shreya",
# }
# print(info)
info={
    "name": "Shreya",
    "class": "12",
    "address" : "Butwal"
}
print(info["name"])
#nested dictionary
student={
    "name": "Shreya",
    "age": 20,
    "sub":{
        "english":30,
        "maths": 40,
        "science": 50
    }
}
print(student["sub"]["maths"])
#set in python
collection = {1,2,3,4,5}
print(collection)
print(type(collection))
print(len(collection))
#set methods
collection = set()
collection.add(1)
collection.add(3)
collection.add(22)
collection.remove(3)
print(collection)

#practice questions
marks= {}
x=int(input("enter marks in maths:"))
marks.update({"maths": x})
x=int(input("enter marks in science:"))
marks.update({"science":x})
<<<<<<< HEAD

print(marks)
=======
>>>>>>> c0db45f86c3bdfe4808836e6f7681524a7fd7d78
