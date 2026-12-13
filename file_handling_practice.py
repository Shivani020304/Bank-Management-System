import json

student = {
    "name": "Shivani",
    "age": 22,
    "course": "Python",
    "city":"Bhopal",
    "pincode":462003
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)
    
with open("student.json", "r") as file:
    data = json.load(file)

print(data)