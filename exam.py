# """
# import json
# a = '{"Name": "Ali", "Age" : 30}'
# b = json.loads(a)
# print(b["Age"])
# print(b)

# fruits = {
#     "name": "Apple",
#     "price": 1300

# }
# x = json.dumps(fruits)
# print(x)

# json.dumps(x,  indent=4, sort_keys=True )
# separator = (",",":")


# import json
# print(json.dumps(["red", "green"]))
# print(json.dumps(["ali"]))

# print(json.dumps(True))
# print(json.dumps(False))
# print(json.dumps(345))
# print(json.dumps(None))


# import datetime
# x = datetime.datetime.now()
# print(x)

# a = datetime.datetime(2024, 3, 4)
# print(a)
# print(a.year)
# print(a.month)
# print(a.day)
# print(a.strftime("%A"))
# print(a.strftime("%B"))
# print(a.strftime("%Y"))


# #Without import the python works with these built-in function
# a = min(2,4,5)
# print(a)

# b = max(3, 5,7)
# print(b)

# x = abs(-34)
# print(x)

# y = pow(2,4)
# print(y)

# import math
# print(math.sqrt(49))
# print(math.ceil(34.557))
# print(math.floor(1.4))
# print(math.pi)


# import math 
# print(math.ceil(333.55))
# print(math.floor(123))
# print(math.sqrt(64))
# print(math.pi)

# import platform
# print(platform.system)
# print(platform.__name__)

# import os
# print(os.name)

# import sys
# print(sys.copyright)
# print(sys.version)


# #Iteration

# fruits = ["A", "B", "C"]
# myter = iter(fruits)
# print(next(myter))

# for i in fruits:
#     print(i)
# # Custom iteration

# class myNum:
#     def __iter__(self):
#         self.a = 1
#         return self

#     def __next__(self):
#         if self.a <= 20:
#             x = self.a
#             self.a += 1
#             return x
#         else:
#             raise StopIteration
# myclass = myNum()
# new = iter(myclass)

# for i in new:
#     print(i)

# print(bool(0))
# print(bool(1))
# print(bool(45))

# # #REgular Expression
# # import re
# # text = "My name is Zahra"
# # a = re.search("My.*Zahra$",text)
# # print(bool(a))




















# #Arrays
# array = [1,2,3,4]
# print(array)
# print(array[1])
# array[1] = 5
# print(array)
# print(array.append(7))

# import mymodule
# mymodule.greeting("Ahmad")
# print(mymodule)


# # class myiteration:
# #     def __iter__(self):
# #         self.a = 1
# #         return self
# #     def __next__(self):
# #         if self.a >= 10:
# #             q =  self.a
# #             self.a += 1
# #             return q
# #         else:
# #             raise StopIteration

# # myexam = myiteration
# # myiter = iter(myexam)
# # for i in myiter:
# #     print(i)

# arrayprin = [1,3, 5,2]
# print(array.copy())
# array.pop(1)
# print(array)
# array.append(20)
# print(array)
# print(2 in array)
# print(array.index(20))

# #Tuple 
# x = (1,3, 5,7)
# y =list(x)
# y[2] = 2
# x = tuple(y)
# print(x)

# car = {
#     "name" : "BMW"
# }
# car.setdefault("color","Blue")
# print(car)
# car.update({"name":"Pride"})
# print(car)
# del car["name"]
# print(car)

# for key,value in car.items():
#     print(key,value)

# new_car = car.copy()
# print("copy:", new_car)

# #fromkeys
# keys = (1,2,3)
# Mydic = dict.fromkeys(key,value)
# print(Mydic)"""

# # def myinfo(name):
# #     print("Hi " + name)
# # myinfo("Ali")

# # while True:
# #     oper = input("Choose an oeration (+,-,*,/) or s(for stop)")
# #     if oper == "s":
# #         break
# #     num1 = input("Enter a num:")
# #     num2 = input("Enter a num:")
# #     result = 0
# #     if oper== "+":
# #         result = num1 + num2
# day = 3
# match day:
#     case 1 : print("Mon")
#     case 2 : print("Mon")
#     case 3 : print("Mon")
#     case 4 : print("Mon")
#     case _ :  print("not ")

# i = 1   
# while i < 5:
#     print(i)
#     if i== 2:
#         break
#     i += 1

# def decorator(fun):
#     def wrapper():
#         print("My name is Zahra")
#         fun()
#         print("My last name is Jafari")
#     return wrapper

# @decorator
# def info():
#     print("My info")
# info()

# x = lambda a: a + 1
# print(x(3))

# def sum(*num):
#     i = 0
#     for n in num:
#         i += n
#     return i
# print(sum(1,33,4,5))


# def student(**name):
#     print("Name:", name["name"])

# student(name="ZAhra")

# num = [1,2,3]
# result = list(map(lambda x: x + 1, num))
# print(result)
# num = [1,2,3]
# result = list(filter(lambda x: x + 1, num))
# print(result)
# num = [1,2,3]
# result = list(sorted( num))
# print(result)


# def countdown(n):
#     if n <= 0:
#         print("Done")
#     else:
#         print(n)
#         countdown(n-1)
# countdown(3)

# def num():
#     yield 1
#     yield 2

# a = num()
# print(next(a))
# print(next(a))


# exp = input ("Enter whole expression: ")
# num1, oper, num2, result = '', '','',0
# if  '+' in exp:
#     num1, oper, num2 = exp .partition("+")
# elif '-' in exp:
#     num1, oper, num2 = exp.partition("_") 
# num1, num2 = float(num1), float(num2)

# if oper == '+':
#     print(num1 + num2)
# elif oper == "-":
#     print(num1 - num2)

# elif oper == '*':
#     print(num1* num2 )

# else:
#     if num2 == 0:
#         print("infinite")
#     else:
#         print(num1 /num2)




# while True:
#     exp = input ("Choose expression or s (for stop) : ").split( ' ')
#     if exp == 's':
#         break

#     exp = input("Enter whole expression: ")
#     num1, oper, num2, result = '', '', '', 0
#     if '+' in exp:
#         num1, oper, num2 = exp.split(" +").partition('+')
#     elif '-' in exp:
#         num1, oper, num2 = exp.split("-").partition('-')
#     elif '*' in exp:
#         num1, oper, num2 = exp.split("*").partition('*')
#     elif '/' in exp:
#         num1, oper, num2 = exp.split("/").partition('/')
#     num1, num2 = float(num1), float(num2)
#     if oper == '+':
#         print(num1 + num2)
#     elif oper == '-':
#         print(num1 - num2)
#     elif oper == '*':
#         print(num1 * num2)
#     elif oper == '/':
#         if num2 == 0:
#             print("Infinite")
#         else:
#             print(num1 / num2)

# while True:
#     exp = input('Enter your expression: ')
#     if '+' in exp:
#         exp = exp.partition('+')
#     elif '-' in exp:
#         exp = exp.partition('-')
#     elif '*' in exp:
#         exp = exp.partition('*')
#     elif '/' in exp:
#         exp = exp.partition('/')
#     else:
#         print('write correction operation')
        
#     num1, oper, num2 = exp
#     num1, num2 = float(num1), float(num2)
#     result = 0
    
#     if oper == '+':
#         result = num1 + num2
#     elif oper == '-':
#         result = num1 - num2
#     elif oper == '*':
#         result = num1 * num2
#     elif oper == '/':
#         result = num1 / num2
        
#     print(result)





# while True:
#     exp = input('Enter your expression :').split(' ')
#     result = float(exp[0])
#     current = 0
#     op = '+'
#     for i in exp[1:]:
#         if i in ['+', '-', '*', '/']:
#             op = i
#         else:
#             current = float(i)
#             if op == '+':
#                 result = result + current
#             elif op == '-':
#                 result = result - current
#             elif op == '*':
#                 result = result * current
#             elif op == '/':
#                 result = result / current
#     print(result)


# while True:
#     exp = input('Enter your expression: ').split(' ')
#     result = float(exp[0])
#     current = 0
#     oper = '+'
#     for i in exp[1:]:
#         if i in '+-*/':
#             oper = i
#         else:
#             current = float(i)
#             if oper == '+':
#                 result = result + current
#             elif oper == '-':
#                 result = result - current
#             elif oper == '*':
#                 result = result * current
#             elif oper == '/':
#                 result = result / current
#     print(result)


    
def tokenize(line):
    """Split an expression into a list of number and operator tokens."""
    tokens = []
    current = ''
    for char in line:
        if char in '+-*/':
            if current:
                tokens.append(current)
                current = ''
            tokens.append(char)
        elif char == ' ':
            if current:
                tokens.append(current)
                current = ''
        else:
            current += char
    if current:
        tokens.append(current)
    return tokens


def evaluate(tokens):
    """Evaluate a token list. * and / before + and -."""
    tokens = tokens[:]

    i = 1
    while i < len(tokens):
        if tokens[i] in '*/':
            left = float(tokens[i - 1])
            right = float(tokens[i + 1])
            if tokens[i] == '*':
                result = left * right
            else:
                result = left / right
            tokens[i - 1] = str(result)
            tokens.pop(i)
            tokens.pop(i)
        else:
            i += 2

    result = float(tokens[0])
    i = 1
    while i < len(tokens):
        right = float(tokens[i + 1])
        if tokens[i] == '+':
            result += right
        else:
            result -= right
        i += 2

    return result


def show_history(history):
    """Print numbered history entries, or a message if empty."""
    if not history:
        print('No calculations yet.')
        return
    for i, entry in enumerate(history, 1):
        print(f'{i}. {entry}')


history = []

while True:
    line = input('Enter calculation (or h for history, q to quit): ').strip()

    if line == 'q':
        break

    if line == '':
        continue

    if line == 'h':
        show_history(history)
        continue

    tokens = tokenize(line)
    result = evaluate(tokens)

    print(f'= {result}')
    history.append(f'{line} = {result}')

    
