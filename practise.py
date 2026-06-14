# print("HELLO WORLD, 'MR. HONOURABLE' ")
# print("Alice\n" * 5)
'''def name():
    print("what's your name?")

name()''' 

'''name = input("wht;s ur name?")
print("hello " + name) '''

'''def add(a, b, c):
    print(b+c, c+a, a+b)

add(1, 2, 3)
'''
    
'''def product_info(product_name, price):
    print("product name: " + product_name)
    print("price: " + str(price))

product_info("white t-shirt " , 19)
product_info(product_name="Jeans" , price="90")'''

'''
food_list = list(('banana', 'apple', 'melon', 'orange'))
print(food_list)
food_list.append('grape')
print(food_list)
food_list.insert(2, "peach")
print(food_list)

food_list.remove("grape")
print(food_list)
food_list.pop()
print(food_list)
del food_list [2]
print(food_list)
'''

'''my_list = [1, 2, 3] 
my_list2 = ["a", "b", "c"] 
combo_list = my_list + my_list2 
print(combo_list)
my_nested_list = [my_list, my_list2]
print(my_nested_list)'''

''' 
alpha_list = [34, 23, 67, 100, 88, 2] 
alpha_list.sort() 
print(alpha_list) 
print(alpha_list[0:2]) '''


# beta_list = ["apple", "banana", "orange"] 
# print(beta_list)
# beta_list[1] = "pear"
# print(beta_list)
'''
for x in range(1,3): 
    beta_list += ['fruit'] 
print(beta_list)

# beta_list = beta_list.copy() 
# print(beta_list)

beta_list = list (beta_list) 
print(beta_list)'''

# number_list = [x ** 2 for x in range(10) if x % 2 == 0] 
# print(number_list)

'''
x = ('apple', 'orange', 'pear')
print(x) 
y = list(x) 
y[1] = 'grape' 
x = tuple(y) 
print(x)
'''
'''

new_dict = {
    "brand" : 'honda',
    "model" : 'civic',
    "year" : '1995'
}
print(new_dict)
x = new_dict["brand"]
print(x)
keys = new_dict.keys()
print(keys)
values = new_dict.values()
print(values)
items = new_dict.items()
print(items)

for x in new_dict: 
  print(x) 

for x in new_dict:
  print(new_dict[x])

for x, y in new_dict.items():
  print(x, y)
'''

# ELIF STATEMENT

'''
a = 56
b = 69 
if b > a: 
    print("true")
elif a == b:
    print("both are equal")
'''

'''
age = 20
if age < 4:
    ticket_price = 0
elif age > 18:
    ticket_price = 15
else:
    ticket_price = 10
print(ticket_price)
'''
# NOT KEYWORD
'''
new_list = [1, 3, 4, 6, 7]
x = 10 
if x not in new_list:
    print("x is not there! nga")
'''

# PASS STATEMENTS
'''
a = 200
b = 600

if b > a:
    pass
'''

# PYTHON LOOPS

# FOR LOOPS

''' for x in "apple":
    print(x) '''

# WHILE LOOP

'''
i = 1 
while i<8:
    print(i)
    i += 1
'''

'''
i = 1 
while i<8:
    print(i)
    if i == 4:
        break
    i += 1
'''

'''
class test_Class:
    z=5

class car(object):
    "doctring"

    def __init__ (self, color, doors, tires):
        "constructor"
        self.color = color
        self.tires = tires
        self.door = doors

    def breaks(self):
        "stop the car"
        return "Braking"
    
    def drive(self):
        "drive the car"
        return "I'm driving!"

'''       
# exercise 1

'''wght = eval(input("Enter the weight in kg : "))
print("Your weight in pounds is : ", wght*2.2)'''
# kg = 2.2 pounds


# exercises 2 (loops)

'''for i in range(3):
    print(i)'''

'''for i in range(6):
    num = eval(input("enter the number : "))
    print(num*num)'''

'''for i in range(3):
    num = eval(input('Enter a number: '))
    print('The result is:', num * 10)'''

# IF STATEMENT

'''grade = eval(input("Enter your grade : "))
if grade >= 60:
    print("You passed ! ")
else:
    print("You failed!")'''

# Exercise 3 (else elif if)

'''temp = eval(input("Enter the temperature in celcius : "))
if temp > 30:
    print("It's hot! ")
else:
    print("It's nice! ")'''

# Exercise 4 (string)

'''x = input("Enter a word : ")
for i in range(len(x)):
    print(x[i])'''

# Exercise 5 (list)

'''scores = []
for i in range(4):
    num = eval(input("enter the score : "))
    scores.append(num)
print(scores)'''

# Exercise 6 (dictionary)

'''prices = {'apple':2, 'banana':1, 'cherry':5}
print(prices)
prices['banana'] = 3
print(prices)'''

# Exercise 7 (Functions)
'''
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False'''

# HW - FUNCTIONS
            
# 1

'''def rectangle_area():
    width = eval(input("Enter the width: "))
    height = eval(input("Enter the height: "))
    area = (width * height)
    return area
print(rectangle_area())'''

# 2 

'''def check_list(numbers):
    for i in numbers:
        if is_even(i):
            print("Even")
        else:
            print("Odd")

check_list([1, 2, 3, 4, 5, 10, 7])'''

# file handling

'''f = open("notes.txt", 'w')
f.write('Hello world!\n')
f.write('Python is awesome!')
f.close()

f = open('notes.txt', 'r')
content = f.read()
print(content)
f.close()'''

# HW - file handling

# 1

'''f = open('vips.txt', 'w')
for i in range(3):
    name = input("Enter names of important people : ")
    # print(name)
    f.write(name + '\n')
f.close()

f = open('vips.txt', 'r')
content = f.read()
print(content)
f.close()

f_read = open('vips.txt', 'r')
f_write = open('uppercase_vips.txt', 'w')
for line in f_read:
    uppercase_line = line.upper()
    f_write.write(uppercase_line)
f_read.close()
f_write.close()

# Verify the uppercase file was created
print("\n--- Contents of uppercase_vips.txt ---")
f_verify = open('uppercase_vips.txt', 'r')
uppercase_content = f_verify.read()
print(uppercase_content)
f_verify.close()'''


# PROJECT 1 : 

'''Project 1 (Level: Easy) — The automated Attendance Logger
The Scenario: Imagine you are a teacher. Instead of typing 
names repeatedly, you want a quick tool to log who showed up 
to class today and save it permanently.

Your Task: Write a program that asks the user how many 
students are present today. Using that number, loop to 
collect each student's name. Store all names in a list. 
Finally, open a file named attendance.txt and save all the 
names into it, each on a new line.'''


'''
studentList = []
student = int(input("enter the no. of students : "))
for i in range(student):
      studentName = input("enter the name of students : ")
      studentList.append(studentName)
print(studentList)

f = open('attendance.txt', 'w')
for name in studentList:
      print(name)
      f.write(name + '\n')
f.close()

f = open('attendance.txt', 'r')
content = f.read()
print(content)
f.close() 

'''




