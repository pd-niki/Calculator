#!/usr/bin/env python
# coding: utf-8

# In[1]:


def add(a, b):
    addition = a + b
    return addition

def substract(a, b):
    substraction = a - b
    return substraction

def multiply(a, b):
    multiplication = a * b
    return multiplication

def divide(a, b):
    division = a / b
    return division

def exponent(a, b):
    exponention = a ** b
    return exponention

def mod(a, b):
    modulus = a % b
    return modulus

def f_divide(a, b):
    f_division = a // b
    return f_division

def mean(list1):
    Sum = 0
    i = 0
    for i in range(len(list1)):
        Sum += list1[i]
    avg = Sum/len(list1)
    return avg

def median(list1):
    median_val = 0
    sorted_list = sorted(list1)
    if len(sorted_list) % 2 == 1:
        median_val = sorted_list[len(sorted_list) // 2] #Because the index starts from '0'
    else:
        v1 = sorted_list[len(sorted_list) // 2]
        v2 = sorted_list[len(sorted_list) // 2 - 1]
        median_val = (v1 + v2) / 2
    return median_val

def mode(list1):
    unique = list(set(list1))
    if len(unique) == len(list1):
        return "No mode"
    Max = list1.count(unique[0])
    s_value = unique[0]
    for j in range(1, len(unique)):
        if(Max < list1.count(unique[j])):
            Max = list1.count(unique[j])
            s_value = unique[j]
    return s_value

def factorial(num):
    if num==0 or num==1:
        return 1
    else:
        return num*factorial(num-1)

flag = '1'
try:
    while(flag == '1'):
        try:
            route = input("Enter (1) for [+, -, *, /, **, %, //]. Enter (2) for [Mean, Median, Mode]. Enter (3) for [Factorial].")
            if(route == '1'):
                val1, val2 = map(float, input("Enter two numbers to calculate: ").split())
                operator = input("Enter the operator: ")

                answer = 0

                if(operator == '+'):
                    print(add(val1, val2))
                elif(operator == '-'):
                    print(substract(val1, val2))
                elif(operator == '*'):
                    print(multiply(val1, val2))
                elif(operator == '/' and val2 != 0):
                    print(divide(val1, val2))
                elif(operator == '**'):
                    print(exponent(val1, val2))
                elif(operator == '%' and val2 != 0):
                    print(mod(val1, val2))
                elif(operator == '//' and val2 != 0):
                    print(int(f_divide(val1, val2)))
                else:
                    print("Invalid Operator or Value Entered!")


            elif(route == '2'):
                list1 = []

                while True:
                    operation = input("Enter an operation (mean, median, mode): ").lower()
                    if operation in ('mean', 'median', 'mode'):
                        break
                    print("Invalid Input! Please enter ONLY 'mean', 'median' or 'mode'.")

                list1 = [float(x) for x in input("Enter the values: ").split()]

                if  not list1:
                    print("Error: You must enter at least one number.")
                elif(operation == "mean"):
                    print(mean(list1))
                elif(operation == "median"):
                    print(median(list1))
                elif(operation == "mode"):
                    print(mode(list1))


            elif(route == '3'):
                num = int(input("Enter a whole number to get it's Factorial: "))

                if(num < 0):
                    print("Please Enter a Non-negative Number!")
                else:
                    print(factorial(num))


            else:
                print("Invalid Choice Entered!")

        except:
            print("Error Detected!")

        while True:
            flag = input("To Continue, Enter (1). To Exit, Enter (0): ")
            if flag in ('1', '0'):
                break
            print("Invalid Input! Please enter ONLY '1' or '0'.")

except:
    print("Error Detected!")        

finally:
    print("Thank you")


# In[ ]:




