
'''In python, decorators are flexible way to modify or extend behavior of functions or methods,
without changing their actual code.
A decorator is essentially a function that takes another function as an argument and returns a new function with enhanced functionality.
Decorators are often used in scenarios such as logging, authentication and memorization, allowing us to add additional functionality to existing functions or methods in a clean, reusable way.
'''



def decorator(func):
    def wrapper():
        print('Before calling the function')
        func()
        print('After calling the function')
    return wrapper
@decorator
def greet():
    print('Hello')
    
greet()

print("*********************************************************************")
def decorator(a_func):
    def wrapper():
        print("Before executing function requering decoration.")
        a_func()
        print("After executing function requering decoration.")
    return wrapper
def function():
    print("Function requiring decoration.")
function()
function = decorator(function)
function()

print("*********************************************************************")

def flowerDecorater(func):
    def newFlowerPot(n):
        print("We are decorating the flower vase.")
        print("You wanted to keep % d flowers in the vase." % n)
        func(n)
        print("Our decorating done.")
    return newFlowerPot
def flowerPot(n):
    print("We have a flower vase.")
flowerPot = flowerDecorater(flowerPot)
flowerPot(5)

print("*********************************************************************")

## Decorator with Parameters
def decorater_name(func):
    def wrapper(*args,**kwargs):
        print("Before execution")
        result = func(*args,**kwargs)
        print("After execution")
        return result 
    return wrapper

@decorater_name
def add(a,b):
    return a+b

print(add(3,4))

print("*********************************************************************")

''' Function a first class object, meaning they can be treated like any other object(such as integers)
This allows funcitons to be assigned to variables, passed as arguments, returned from other functions and 
stored in data stractures enabling flexible. programming patterns, including decorators.'''

def greet(n):
    return f"Hello , {n}!"
say_hi = greet
print(say_hi("Alice"))

print("*********************************************************************")
def apply(f,v):
    return f(v)
res = apply(say_hi,"Bob")
print(res)

print("*********************************************************************")

def make_mult(f):
    def mult(x):
        return x * f
    return mult
dbl = make_mult(2)
print(dbl(5))

print("*********************************************************************")