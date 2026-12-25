student = {
    "Name": "Kunal",
    "City": "Pune",
    "Company": "TCS"
}

print(student)
print(student["City"])
# print(student["Cityyyy"])   # error
print(student.get("City"))
print(student.get("Cityyyy"))   # None

student["City"] = "Khadakwadi"

print(student)