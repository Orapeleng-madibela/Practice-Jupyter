'''
Write program that prompt the user to enter their name and age,
if their age if 18 or more it means the user is eligible to
vote. 
'''

name = input("Enter your name: ")
print(f'Hello {name}!!')

age = int(input(f'How old are you {name}? '))
if age >= 18:
    print(f"{name} you are {age} years old, so you are eligible to vote")
else:
    print(f"{name} since you are {age} years old, you are not eligible to vote.")
