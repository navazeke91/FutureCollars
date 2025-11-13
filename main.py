from importlib.metadata import always_iterable
from traceback import print_tb

message = "Hello"
print(message)

message = message + "World"
print(message)

#integers
counter = 2
print(counter)

#floating-points
weight_sum = 10.5
print(weight_sum)

#Strings
message1 = 'Hello World'
print(message1)
message2 = "Hello World"
print(message2)
message3 = '''
Hello
World
123
python
:D
'''
print(message3)

#BooLean (only true or false)
always_true = True
print(always_true)
always_false = False
print(always_false)

#None
nothing_here = None
print(nothing_here)

#Math operators
a = 1.5
b = 0.5
print(a + b)
print(a - b)
print(a * b)
print(a / b)

a = 2
b = 3
print (a ** b) #2 * 2 * 2
print(b % a) #Reminder from division (e.g check if number odd/even)


#Comparing objects
var1 = 5
var2 = 10
print(var1 == var2)
var1 = 5
var2 = 10
print(var1 == var2)
print(var1 != var2)
print(var1 < var2)
print(var1 <= var2)
print(var1 > var2)
print(var1 >= var2)

#Logical operator
#OR <- at least one True
print(True or True)
print(True or False)
print(False or True)
print(False or False)

#AND
print (True and True)
print (True and False)
print (False or True)
print (False or False)


#NOT
print (not False)
print (not True)


print()

print(bool(-1)) #True
print(bool(1)) #True
print(bool(2)) #True
print(bool(0))   #False
print(bool(0.0)) #False
print(bool(0.1)) #True
print(bool("")) #False
print(bool(" ")) #True
print(bool("something")) #True
print(bool(None)) #False

#checking variable type
a = "text"
print(type(a))

print(type(a) is str)
print(type(a) is not str)

print("1" + "2")
print(int("1") + int("2"))


#text operations
print("Hello" + " " + "world")
print("Hello" * 5)

var1 = "a"
var2 = 2
print("Text for %s formatting %i" % (var1, var2)) #deprecated"

print ("This is the {} program line, containing word".format(134, "hello"))

text = "Hello World"
print(f"This is my text {text}")

#input from user
print("What's your name?")
user_name = input()
print(f"Your name is {user_name}")

age = int(input("How old are you"))
age_after_10years =  age + 10
print(f"Your are {age} years old, in 10 years you will be {age_after_10years} years old")

#additional text formatting
print("My favorite book is \"Harry Potter\" J.K. Rowling")
print("My favorite book is 'Harry Potter' J.K. Rowling")

print("Hello World")
print("Hello World")