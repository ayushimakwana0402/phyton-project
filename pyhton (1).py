# 1.Python program to display: 
print("Hello World.")

#Output:
#Hello World.

#-----------------------------------------------

#2) Python Program to Work with Data Types.
a = 10          
b = 12.5        
c = "Python"    
d = True        
e = 3 + 4j             

print("Integer:", a)
print("Float:", b)
print("String:", c)
print("Boolean:", d)
print("Complex:", e)

#Output:
#Integer: 10
#Float: 12.5
#String: Python
#Boolean: True
#Complex: (3+4j)
    
#-----------------------------------------------

#3) Built-in Functions
numbers = [10, 20, 30, 40]

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

#Output:
#Length: 4
#Maximum: 40
#Minimum: 10
#Sum: 100

#-----------------------------------------------

#4) Type Conversion
a = "100"
b = int(a)
c = float(a)

print("Integer:", b)
print("Float:", c)

#Output:
#Integer: 100
#Float: 100.0

#-----------------------------------------------

#5) Operators in Python

a = 15
b = 4

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Power:", a ** b)
print("Logical AND:", True and False)
print("Bitwise AND:", a & b)
max_value = a if a > b else b
print("Max value:", max_value)

#Output:
#Addition: 19
#Subtraction: 11
#Multiplication: 60
#Division: 3.75
#Modulus: 3
#Power: 50625
#Logical AND: False
#Bitwise AND: 2
#Max value: 10

#-----------------------------------------------

#6) Input & Print
name = input("Enter your name: ")
age = input("Enter your age: ")

print("Name:", name)

#Output:
#Enter your name: XYZ
#Enter your age: 20
#Name: XYZ
#Age: 20

#-----------------------------------------------

#7) Conditional Statements
# If-Else Statement

num = int(input("Enter a number: "))
if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

#Sample Output:
#Enter a number: 5
#Positive Number

#-----------------------------------------------

#8) Iterative Statements

for i in range(1, 6):
    print(i)

#Output:
#1
#2
#3
#4
#5
 
#-----------------------------------------------

#9) Control Transfer Statement
for i in range(1, 11):
    if i == 6:
        break
    print(i)

#Output:
#1
#2
#3
#4
#5

#-----------------------------------------------

#10) String Indexing and Slicing
text = "Python"

print("First Character:", text[0])
print("Last Character:", text[-1])
print("First Three Characters:", text[0:3])
print("Last Three Characters:", text[3:6])

#Output:
#First Character: P
#Last Character: n
#First Three Characters: Pyt
#Last Three Characters: hon

#-----------------------------------------------

#11) File Read and Write
f = open("demo.txt", "w")
f.write("Hello World\n")
f.write("Welcome to Python")
f.close()
f = open("demo.txt", "r")
print(f.read())
f.close()

#Output
#Hello World
#Welcome to Python

#-----------------------------------------------

#12) Copy File Content
f1 = open("demo.txt", "r")
data = f1.read()
f1.close()
f2 = open("copy.txt", "w")
f2.write(data)
f2.close()
print("File copied successfully.")

#Output
#File copied successfully.
#Contents of copy.txt:
#Hello World
#Welcome to Python

#-----------------------------------------------

#13) Frequency of Character
text = input("Enter a string: ")
for ch in set(text):
    print(ch, "=", text.count(ch))

#Output:

#Input
#Enter a string: python

#Output:
#p = 1
#y = 1
#t = 1
#h = 1
#o = 1
#n = 1

#-----------------------------------------------

#14) Print Each Line
f = open("demo.txt", "r")
for line in f:
    print(line)

f.close()

#Output
#Hello World
#Welcome to Python

#Output
#Hello World
#Welcome to Python

#-----------------------------------------------

#15) Count Characters, Words, and Lines
f = open("demo.txt", "r")
text = f.read()
f.close()
characters = len(text)
words = len(text.split())
lines = len(text.split("\n"))
print("Characters:", characters)
print("Words:", words)
print("Lines:", lines)

#Output
#Hello World
#Welcome to Python

#Output
#Characters: 31
#Words: 5
#Lines: 2

#-----------------------------------------------

#16) Create List Objects in Different Ways

list1 = [10, 20, 30]
list2 = list((40, 50, 60))
list3 = list("Python")
list4 = []

print("List1:", list1)
print("List2:", list2)
print("List3:", list3)
print("List4:", list4)

#Output
#List1: [10, 20, 30]
#List2: [40, 50, 60]
#List3: ['P', 'y', 't', 'h', 'o', 'n']
#List4: []

#-----------------------------------------------

#17) List Functions / Methods
numbers = [10, 20, 30]

numbers.append(40)
print("Append:", numbers)

numbers.insert(1, 15)
print("Insert:", numbers)

numbers.remove(20)
print("Remove:", numbers)

numbers.sort()
print("Sort:", numbers)

numbers.reverse()
print("Reverse:", numbers)

print("Length:", len(numbers))

#Output
#Append: [10, 20, 30, 40]
#Insert: [10, 15, 20, 30, 40]
#Remove: [10, 15, 30, 40]
#Sort: [10, 15, 30, 40]
#Reverse: [40, 30, 15, 10]
#Length: 4

#-----------------------------------------------

#18) Create Tuple Objects in Different Ways
t1 = (10, 20, 30)
t2 = tuple([40, 50, 60])
t3 = tuple("Python")
t4 = ()

print("Tuple1:", t1)
print("Tuple2:", t2)
print("Tuple3:", t3)
print("Tuple4:", t4)

#Output
#Tuple1: (10, 20, 30)
#Tuple2: (40, 50, 60)
#Tuple3: ('P', 'y', 't', 'h', 'o', 'n')
#Tuple4: ()

#-----------------------------------------------

#19) Python Program to Print Pattern
for i in range(1, 6):
    print("*" * i)

#Output
#*
#**
#***
#****
#*****

#-----------------------------------------------

#20) Python Program Demonstrating Tuple Functions/Methods
t = (10, 20, 30, 20, 40)

print("Tuple:", t)
print("Length:", len(t))
print("Maximum:", max(t))
print("Minimum:", min(t))
print("Count of 20:", t.count(20))
print("Index of 30:", t.index(30))

#Output
#Tuple: (10, 20, 30, 20, 40)
#Length: 5
#Maximum: 40
#Minimum: 10
#Count of 20: 2
#Index of 30: 2

#-----------------------------------------------

#21) Create Set Objects in Different Ways
s1 = {10, 20, 30}
s2 = set([40, 50, 60])
s3 = set("Python")
s4 = set()

print("Set1:", s1)
print("Set2:", s2)
print("Set3:", s3)
print("Set4:", s4)

#Output
#Set1: {10, 20, 30}
#Set2: {40, 50, 60}
#Set3: {'P', 'y', 't', 'h', 'o', 'n'}
#Set4: set()

#-----------------------------------------------

#22) Set Functions/Methods Example
s = {10, 20, 30}

s.add(40)
print("Add:", s)

s.remove(20)
print("Remove:", s)

s.update({50, 60})
print("Update:", s)

print("Length:", len(s))

#Output
#Add: {40, 10, 20, 30}
#Remove: {40, 10, 30}
#Update: {40, 10, 50, 60, 30}
#Length: 5

#-----------------------------------------------

#23) Create Dictionary Objects in Different Ways
d1 = {"Name": "Anikt", "Age": 20}
d2 = dict(Name="Rahul", Age=21)
d3 = dict([("City", "Rajkot"), ("State", "Gujarat")])
d4 = {}

print("Dictionary1:", d1)
print("Dictionary2:", d2)
print("Dictionary3:", d3)
print("Dictionary4:", d4)

#Output
#Dictionary1: {'Name': 'Anikt', 'Age': 20}
#Dictionary2: {'Name': 'Rahul', 'Age': 21}
#Dictionary3: {'City': 'Rajkot', 'State': 'Gujarat'}
#Dictionary4: {}

#-----------------------------------------------

#24) Dictionary Functions/Methods Example
student = {"Name": "Ayushi", "Age": 20}

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

student.update({"City": "Jamnagar"})
print("Updated:", student)

student.pop("Age")
print("After Pop:", student)

#Output
#Keys: dict_keys(['Name', 'Age'])
#Values: dict_values(['Anikt', 20])
#Items: dict_items([('Name', 'Anikt'), ('Age', 20)])
#Updated: {'Name': 'Anikt', 'Age': 20, 'City': 'Jamnagar'}
#After Pop: {'Name': 'Anikt', 'City': 'Jamnagar'}

#-----------------------------------------------

#25) Return Multiple Values from Function

def numbers():
    return 10, 20, 30

a, b, c = numbers()

print(a)
print(b)
print(c)

#Output
#10
#20
#30

#-----------------------------------------------

#26) Local and Global Variables Example
x = 100

def demo():
    y = 50
    print("Global Variable:", x)
    print("Local Variable:", y)

demo()

#Output
#Global Variable: 100
#Local Variable: 50

#-----------------------------------------------

#27) Lambda Function Example
# Lambda Function

square = lambda x: x * x

print("Square:", square(5))

#Output
#Square: 25

#-----------------------------------------------

#28) Turn 60 Years Old Message
age = int(input("Enter your age: "))

if age >= 60:
    print("You are 60 years old or above.")
else:
    print("You are below 60 years old.")

#Output
#Enter your age: 60
#You are 60 years old or above.

#-----------------------------------------------

#29) Even or Odd Message
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

#Output
#Enter a number: 8
#Even Number

#-----------------------------------------------

#30) Fibonacci Series Generator
n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

#Output
#Enter number of terms: 7
#0 1 1 2 3 5 

#-----------------------------------------------

#31) Reverse a String
text = input("Enter a string: ")

print("Reverse String:", text[::-1])

#Output
#Enter a string: Python
#Reverse String: nohtyP

#-----------------------------------------------

#32) Armstrong Number Check
num = int(input("Enter a number: "))

temp = num
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** 3
    temp = temp // 10

if num == sum:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

#Output
#Enter a number: 153
#Armstrong Number

#-----------------------------------------------

#33) Palindrome Check
text = input("Enter a string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

#Output
#Enter a string: madam
#Palindrome

#-----------------------------------------------

#33) Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("Factorial:", factorial(num))

#Output
#Enter a number: 5
#Factorial: 120

#-----------------------------------------------

#34) Check for Vowel
ch = input("Enter a character: ")

if ch.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")

#Output
#Enter a character: a
#Vowel

#-----------------------------------------------

#35) Length of List or String
my_list = [10, 20, 30, 40]
text = "Python"
print("Length of List:", len(my_list))
print("Length of String:", len(text))

#Output
#Length of List: 4
#Length of String: 6

#-----------------------------------------------
