student = {
    "Name": "Kunal",
    "City": "Pune",
    "Company": "TCS"
}

student.pop("Company")
print(student)

student["class"] = "TE"
print(student)

student.popitem()
print(student)

# del student["City"]
# print(student)

# student.clear()
# print(student)

print(student.keys())
print(student.values())
print(student.items())