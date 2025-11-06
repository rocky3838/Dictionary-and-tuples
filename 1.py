my_dict = {'Name':"samar", 'age':8}
print(my_dict)  # Output: {'Name': 'samar', 'age': 9}

my_dict['age'] = 9
print(my_dict)  # Output: {'Name': 'samar', 'age':10 }

my_dict['address'] = 'Banglore, India'
print(my_dict)  # Output: {'Name': 'samar', 'age': 10, 'address': 'Banglore, India'}

my_dict.pop('age')
print(my_dict)  # Output: {'Name': 'samar', 'address': 'Banglore, India'}

my_dict.clear()
print(my_dict)  # Output: {}

