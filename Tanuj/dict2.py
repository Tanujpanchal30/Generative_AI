student = {'Name': 'Tanuj' , 'Age': 20 }

print("Name:", student['Name'])

student['Course'] = 'Data Science'
print(student)

student['Age'] = 21
print(student)

del student['Course']
print(student)
