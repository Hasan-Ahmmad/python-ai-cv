# # tuple analyzer

# num = []

# for i in range(10):
#     nm = int(input())
#     num.append(nm)

# num = tuple(num)

# print(num)

# print("length:", len(num))

# print("first:", num[0])

# print("last:", num[-1])

# print("max:", max(num))

# print("min:", min(num))

# print("sum:", sum(num))

# print("avg:", sum(num)/len(sum))

# cnt_even = cnt_odd = 0

# for x in num:
#     if x % 2 == 0:
#         cnt_even += 1
#     else:
#         cnt_odd += 1

# print("even:", cnt_even)

# print("odd:", cnt_odd)










# # tuple slicing

# num = []

# for i in range(10):
#     a = int(input())
#     num.append(a)

# num = tuple(num)

# print("First 5 elements:")
# print(num[:5])

# print("Last 5 elements:")
# print(num[5:])

# print("even indexes: ")
# print(num[::2])

# print("reverse:")
# print(num[::-1])

# print("Every second element:")
# print(num[::2])

# print("middle elements:")
# print(num[4:6])











# # search & frequency

# num = []

# for i in range(10):
#     a = int(input())
#     num.append(a)

# num = tuple(num)

# a = int(input("target number:"))

# if a in num:
#     print(a,"exist in num")

#     print("occurence:")
#     print(num.count(a))

#     print("First occurence:")
#     print(num.index(a))

#     print("last occurence:")
#     print(len(num)-1 - num[::-1].index(a))

# else:
#     print(a,"not found in tuple")
    










# tuple modification

num = (10, 20, 30, 40, 50)

num = list(num)

num[1] = 100
num[-1] = 500
num.insert(2,25)
num.remove(30)

num = tuple(num)

print(num)
