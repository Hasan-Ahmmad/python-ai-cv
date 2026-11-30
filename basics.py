# # largest among three

# a = int(input("Enter first number: "))

# b = int(input("Enter second number: "))

# c = int(input("Enter third number: "))

# if a>=b and a>=c:
#     print(a, "is largest")
# elif b>=a and b>=c:
#     print(b, "is largest")
# else:
    
#     print(c, "is largest")






# # time converter

# a = int(input())

# hr = a//3600

# a %= 3600

# min = a//60

# a %= 60

# print("Hours ", hr)

# print("Minutes ",min)

# print("Seconds ", a)






# # bill calculate

# bill = float(input())

# serviceCharge = int(input())

# friend = int(input())

# bill += bill*(serviceCharge/100)

# print("Bill per each: ", bill/friend)





# # leap year

# year = int(input())

# if year%400 ==0 or (year%4 == 0 and year%100 != 0):
#     print(year, "is Leap year")
# else:
#     print(year, "is Not leap year")





# # grade calculation

# mark = []

# total = average = 0

# for i in range(5):
#     num = int(input("Enter the mark: "))

#     while (num>100 or num<0):
#         print("Invalid mark")
#         num = int(input("Enter the mark: "))

#     mark.append(num)

# total = sum(mark)
# average = total/5

# if average>=80:
#     print("Grade: A+")
# elif average >=70:
#     print("Grade: A")
# elif average>=60:
#     print("Garde: A-")
# elif average>=50:
#     print("Grade: B")
# elif average>=40:
#     print("Grade: C")
# else:
#     print("Grade: F")

# print("Average: ", average)






# # divisibility cheak

# num = int(input("enter the number: "))

# cnt1 = cnt2 = cnt3 = cnt4 = 0

# for i in range(1,num+1):
#     if i%3 == 0:
#         cnt1 +=1
#     if i%5 == 0:
#         cnt2 +=1
#     if i%3 == 0 and i%5 == 0:
#         cnt3 +=1
#     if i%3 != 0 and i%5 !=0:
#         cnt4 +=1
    
# print("by 3:", cnt1)
# print("by 5:", cnt2)
# print("by both:",cnt3)
# print("by none:", cnt4)





# # collatz sequence

# num = int(input("enter the number: "))

# print(num, end=" ")
# i = 0
# while num>1:
#     if num%2 == 0:
#         num //=2
#         i +=1
#         print(num , end=" ")
#     else:
#         num *=3
#         num +=1
#         i +=1
#         print(num, end=" ")

# print()
# print("steps:", i)





# euclidean distance

# import math

# x1 = int(input())
# x2 = int(input())
# y1 = int(input())
# y2 = int(input())

# print(math.sqrt((x1-x2)**2 + (y1-y2)**2))





# basic calculator

# flag = True

# while flag:
#     num1 = int(input("Enter number 1: "))
#     num2 = int(input("Enter number 2: "))

#     op = input("enter the operator:")

#     if op == "+":
#         print(num1+num2)

#     elif op == "-":
#         print(num1-num2)

#     elif op == "*":    
#         print(num2*num1)

#     elif op == "/":

#         if num2 == 0:
#             print("invalid division")
#             while num2 == 0:
#                 num2 = int(input("enter number 2 again: "))

#         print(num1/num2)

#     elif op == "%":
#         if num2 == 0:
#             print("invalid modulo")
#             while num2 == 0:
#                 num2 = int(input("enter number 2 again: "))

#         print(num1%num2)

#     elif op == "**":
#         print(num1**num2)

#     else:
#         print("Invalid operator")

#     user = input("do you wan to continue more calculation? ")

#     if user.lower() == "no":
#        flag = False 

# print("calculation ended")





# prime number and related operation

# n = int(input("enter the number: "))

# is_prime = True

# if n<=1:
#     is_prime = False
# else:
#     for i in range(2, n):
#         if n%i == 0:
#             is_prime = False
#             break

# if is_prime:
#     print(n, "is a prime number")
# else:
#     print(n, "is not a prime number")

# cnt1 = sum = 0
# prime = []

# for i in range(2, n+1):

#     flag = True

#     for j in range(2,i):
#         if i % j == 0:
#             flag = False
#             break

#     if flag:    
#         cnt1 += 1
#         sum += i
#         prime.append(i)

# print("total number of prime: ", cnt1)

# print("sum of prime: ", sum)

# print("prime numbers are: ")
# print(prime)


# factor = []

# factor_sum = 0

# for i in range(1, n+1):
#     if n % i == 0:
#         factor.append(i)

#         if i != n:
#             factor_sum += i

# print("factors of ", n ," are:")
# print(factor)

# if factor_sum == n:
#     print(n, "is a prefect number")
# else:
#     print(n, "is not a perfect number")
    




# number guessing game

# n = 57
# attempt = 0
# for i in range(7):

#     num = int(input("enter you guessed number:"))

#     attempt = i+1

#     if num == n:
#         print("OMG! it's ", num)
#         break
#     elif num > n:
#         print("Too high, guess again")
#     elif num < n:
#         print("Too low. Guess again")
    


# print("your attempt number: ", attempt)
# if attempt == 7:
#     print("The nbumber is: ", n)






# electricity bill

name = input("enter your name: ")

unit = int(input("enter your used units: "))

while unit < 1:
    print("enter valid unit please! ")
    unit = int(input())

bil = 0

if unit <= 100:
    bil += unit * 5
elif unit <= 200:
    bil += 100 * 5
    bil += (unit-100)*7
elif unit <= 300:
    bil += 100 * 5
    bil += 100 * 7
    bil += (unit-200) * 10
else:
    bil += 100 * 5
    bil += 100 * 7
    bil += 100 * 10
    bil += (unit-300) * 12

extra_charge = 0

if bil>2000:
    extra_charge = bil*(0.05)
    bil += extra_charge

print("Name:", name)

print("Consumed unit:", unit)

print("Total bill:", bil)

if extra_charge > 0:
    print("Added extra 5% :", extra_charge)








