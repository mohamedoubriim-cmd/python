#number = [1, 3, 6, 8]
#namns = ["Hassan", "Simo", "Lina"]
#mixed = ["Souad", 24, True]
#number.append(7)
#number.remove(3)
#number.sort()
#print(number)
#print(namns)
#print(mixed)

person = {
   "namn": "Sara",
    "age": 25,
    "city": "Stockholm"

}
print(person)
print(person["age"])

students = [
    {'namn':'Ali', 'age': 20, 'grade': 'A'},
    {'namn':'Sara', 'age': 21, 'grade': 'B'},
    {'namn':'Omar', 'age':22 , 'grade': 'C'}
]
for student in students:
    print('Name:', student['namn'])
    print('Age:', student['age'])
    print('Garde:', student['grade'])
    print('-----')