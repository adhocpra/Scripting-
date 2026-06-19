#Documentation
def sq_num(x):
    return x**2
print(sq_num(5))

square = lambda x: x**2
print(square(5))
#Map function applies a function to all the items in an input list. It returns a map object (an iterator), which can be converted into a list or other iterable.    
range(1,11) # 1 to 10
sequence=(list(range(1,11)))
print(list(map(sq_num, sequence)))
print(list(map(lambda x: x**2, sequence)))

#Filter function constructs an iterator from elements of an iterable for which a function returns true. It returns a filter object (an iterator), which can be converted into a list or other iterable.
filter(lambda x:x%2==0,sequence) # filter even numbers
print(list(filter(lambda x:x%2==0,sequence)))
print(1%2==0) #`False
print(2%2==0) #`True

#Modules, Libraries, and Packages
#A module is a file containing Python definitions and statements. A library is a collection of modules
import os
print(os.getcwd()) # get current working directory
print(os.listdir()) # list files in current directory   
print(os.getcwd())


nested_list=[
    [1,2,3],
    ["a", "b", "c"],
    ["pie", "is", "good"],
    [True, False, True]
]
print(nested_list[3][2] )


person= {
    "name": "John",
    "age": 30,
    "city": "New York",
    "job": "Developer",
    "fruit": "apple",

}
print(person.keys())
print(person.values())
print(person.items())
print((person)["age"])

print((person)["name"])
print(person.get("name"))

x=10
while x%2==0:
    print("Even")
    x+=1
"""for i in  range  (0,101):
 if i%2==0:
    print(f"{i} is even")
 else:
    print(f"{i} is odd")

    num=int(input("Enter a number: "))
    while num>0:
       print(num)
       num-=1
if num==0:
 print("Blast")"""
       
"""name=input("Enter your name: ")
def greet(name):
    print(f"Hello, {name}!")
    
greet(name)"""

a,b=int(input("Enter first number: ")), int(input("Enter second number: "))
def calculate(a,b):
    return (a+b,a-b,a*b, a/b)
print(calculate(a,b))

def sq(a):
    return a**2
print(sq(a))

def is_even(a,b):
    return a%2==0 or b%2==0
print(is_even(a,b))

def cecius_to_fahrenheit(a,b):
    return (a*9/5)+32, (b*9/5)+32
print(cecius_to_fahrenheit(a,b))

def perimeter_and_area(a,b):
   perimeter= 2*(a+b)
   area=a*b
   print(perimeter,area)
perimeter_and_area(a,b)

def is_positive(a,b):
    return a>0 ,b>0
print(is_positive(a,b))

def max_of_two(a,b):
   if a>b:
       print(f"{a} is greater than {b}")
   elif b>a:
         print(f"{b} is greater than {a}")
   else:
       print("Both numbers are equal")
max_of_two(a,b)

string= input("Enter a string: ")
n=int(input("Enter a number: "))
def repeat_string(string,n):
    return string*n
print(repeat_string(string,n))

def count_vowels(hello):
    count=0
    for char in hello:
        if char.lower() in "aeiou":
            count+=1
    return count
print(count_vowels(string)) 

def is_palimdrome():
    string= input ("Enter a string:")
    string=string.replace(" ","").lower()
    return string==string[::-1]
print(is_palimdrome())
