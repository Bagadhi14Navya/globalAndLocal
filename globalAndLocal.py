#global and local variables
#function outside and inside the function is called global variables
#a variable defines above the function and is accessible through the entire global space is called global variable
#a variable is inside the function local variable

'''#first case of global variable
a=3
def check():
    print("inside value is",a)
check()
print("outside value is",a)'''

'''#second case of global variable
a=3
def check1():
    a=2
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''
    
'''#third case of both global variable and local variable

a=7
def check2():
    a=2
    print("value of a",a)
    a=3
    print("value of 2nd a",a+2)
    b=5
    b=a+b
    print("value of b",b)
check2()
print("value of a",a)
print("value of b",b)'''

#usage of global keyword
#when user wants to access the global variable inside the function directly and carried forward the updated the value even the outside the function tehn we need to global keyword
'''global a,b
a=5
b=3
def final():
   
    print("inside function is",a)
    a=10
    print("the updated value is",a)
    b=a+b
    print("the value of b",b)
final()
print("value of a",a)
print("value of b",b)'''

#generators
#no tuple comprehension in above cases if we remove those braces and keep parenthesis and the outcome is generator
#syntax:[expresion for i in collection or range
'''a=[i for i in range(16)]
print(a)
print(type(a))'''#list

'''a=(i for i in range(16))
print(a)
print(type(a))#generator
'''

'''a=(i for i in range(16))
print(*a)
print(type(a))
print(tuple(a))
print(set(a))'''

#generator is also a function which can can be used as an iterator (loop) by producing group of values,where we use "yield keyword
#yeild vs return
#return will terminate the function whereas yeild can pass the function and go on with every successive iteration
'''a,b=[int(x) for x in input("enter 2 values").split(" ")] #used in [],()
def check(a,b):
    while a<=b:
        yield a
        a=a+1
print(*check(a,b))
'''
'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        #return a
    return a    
print(*check(a,b))   ''' 


#yeild vs return
'''def mygen():
    #return "python"
    #return "java"
    #return "ds"
    return "python","java","ds"
print(*mygen())'''


'''def mygen():
    yield "vja"
    yield "hyd"
    yield "vzg"
print(*mygen())'''

#next()
#d=mygen()
'''print(next(d))
print(next(d))
print(next(d))'''

'''def fibonacci(n):
    a, b = 0, 1
    result = []

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result


n = int(input("Enter number of terms: "))
print(fibonacci(n))'''







