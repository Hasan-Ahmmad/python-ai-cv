# # basics operations

# a = [2,3,4,5,67,90]

# Max = Min = a[0] 
# Sum = avg = cnt1 = 0

# for x in a:
#     Max = max(Max, x)

#     Min = min(Min, x)

#     Sum += x

#     if x%2 == 0:
#         cnt1 +=1

# print("Max value ", Max)

# print("Min value ", Min)

# print("sum ", Sum)

# print("average value ", Sum/len(a))

# print("Even number ", cnt1)








# # making list distinct

# numbers = [1, 2, 3, 2, 4, 1, 5, 3]

# a = []

# for i in numbers:
#     if i not in a:
#         a.append(i)

# print(a)









# # finding second largest distinct element

# n = int(input("Enter list size: "))

# number = []

# for i in range(n):
#     x = int(input())
#     number.append(x)

# a = list(set(number))

# if len(a) <2:
#     print("No second largest element")
# else:
#     a.sort()

#     print("Second largest element is:", a[-2])







# # without sorting

# n = int(input("Enter list size: "))

# number = []

# for i in range(n):
#     x = int(input())
#     number.append(x)

# a = number[0]
# b = 0

# for i in range(1,n):
#     if number[i]>a:
#         b = a
#         a = number[i]
#     elif number[i] > b and number[i] !=a:
#         b = number[i]    

# if b == 0:
#     print("No second largest element")
# else:
#     print("Second largest element is:", b)









# # list analyzer

# n = int(input("enter number of elements: "))

# a = []

# Sum = avg = cnt1 = cnt2 = 0

# mx = 0
# mn = float('inf')

# for i in range(n):
#     val = int(input())
#     a.append(val)

#     Sum += val

#     if val % 2 == 0:
#         cnt1 += 1
#     else:
#         cnt2 += 1

#     mx = max(val,mx)
#     mn = min(val,mn)

# avg = Sum/len(a)

# print("the list is below: ")
# print(a)

# print("length of list", len(a))

# print("First element: ", a[0])

# print("Last element: ", a[-1])

# print("sum of element:", Sum)

# print("average value of list:", avg)

# print("maximum element:", mx)

# print("minimam element:", mn)

# print("even:", cnt1)

# print("odd:", cnt2)











# # list modification

# num = [10, 20, 30, 40, 50]

# num.append(60)

# num.insert(1, 15)

# num.remove(30)

# num[2] = 25

# last = num.pop()

# print(num)

# print("popped element:", last)

# idx = int(input("which index want to remove: "))

# val = num.pop(idx)

# print(num)

# print("popped element:", val)











# # search and count in list

# n = int(input("number of elements: "))

# num = []

# for i in range(n):
#     x = int(input())
#     num.append(x)

# val = int(input("target value: "))

# if val in num:
#     print(val, "exist in the list")
# else:
#     print(val, "dont exist in list")

# print(num.count(val), "time", val, "in the list")

# fre = []

# for i in range(len(num)):
#     if num[i] == val:
#         fre.append(i)

# if fre:
#     print("first occurence index of ", val, "is", fre[0])

#     print("last occurence index of ", val, "is", fre[-1])

#     print("all index: ", end="")

#     for i in fre:
#         print(i," ", end="")










# # separate even or odd numbers

# n = int(input("number of element: "))

# num = []

# for i in range(n):
#     x = int(input())
#     num.append(x)

# even = []
# odd = []

# for i in num:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)

# print(even)

# print(odd)

# print("even number:", len(even))

# print("odd number:", len(odd))

# print("sum of even:", sum(even))

# print("sum of odd", sum(odd))










# # reverse and rotate list

# n = int(input("element number:"))

# num = []

# for i in range(n):
#     a = int(input())
#     num.append(a)

# rev = num[::-1]

# # for i in range(n-1, -1, -1):
# #     print(num[i]," ", end="")
# # print()

# for i in rev[::-1]:
#     print(i, " ", end="")
# print()

# k = int(input("rotate position:"))

# k %= len(num)

# right_rotate = num[-k:] + num[:-k]

# left_rotate = num[k:] +num[:k]

# print(right_rotate)

# print(left_rotate)










# # remove duplicate by preserving order


# num = [10, 20, 30, 20, 10, 20, 40, 20]

# unique = []

# for i in num:
#     if i not in unique:
#         unique.append(i)

# dup = len(num) - len(unique)

# print("after removing diplicate:")
# print(unique)

# print("Number of duplicate", dup)


# # using set (does not preserve order)


# unq = set(num) 

# print(unq)











# second largest & second smallest

# num = [2, 5, 1, 9, 3, 9, 1]

# num.sort()

# print("largest:", num[-1])

# for i in range(len(num)-2, -1, -1):
#     if num[i] != num[-1]:
#         print("second largest:", num[i])
#         break

# print("smallest:", num[0])

# for i in range(1,len(num)):
#     if num[i] != num[0]:
#         print("second smallest:", num[i])
#         break

# if num[0] == num[-1]:
#     print("No second largest or smallest valuee exist in list")


# without sorting


# Large1 = num[0]
# Large2 = 0

# Small1 = num[0]
# Small2 = float('inf')

# for i in range(1,len(num)):
#     if num[i]>Large1:
#         Large2 = Large1
#         Large1 = num[i]
#     elif num[i]>Large2 and num[i] != Large1:
#         Large2 = num[i]

#     if num[i]<Small1:
#         Small2 = Small1
#         Small1 = num[i]
#     elif num[i]<Small2 and num[i] != Small1:
#         Small2 = num[i]

# print("largest:", Large1)
# print("second largest:", Large2)

# print("smallest:", Small1)
# print("second smallest:", Small2)










# # matrix operation using nested loop


# r = int(input("enter row: "))

# c = int(input("enter colomn: "))

# num = []

# for i in range(r):
#     row = []
#     for j in range(c):
#         x = int(input())
#         row.append(x)

#     num.append(row)

# total_sum = 0

# row_sum = []

# colomn_sum = [0] * c

# mx = float('-inf')

# mn = float('inf')

# margin_sum = 0

# for i in range(len(num)):

#     r_sum = 0

#     for j in range(len(num[i])):

#         print(num[i][j], end=" ")

#         if mn > num[i][j]:
#             mn = num[i][j]

#         if mx < num[i][j]:
#             mx = num[i][j]

#         if r == c:
#             if i == j:
#                 margin_sum += num[i][j]

#         r_sum += num[i][j]

#         colomn_sum[j] += num[i][j]

#         total_sum += num[i][j]

#     row_sum.append(r_sum)
#     print()

# print("total sum:",total_sum)

# print("row sum:")
# print(row_sum)

# print("colomn sum:")
# print(colomn_sum)

# print("Maximum value:", mx)

# print("minimum value:", mn)

# if r == c:
#     print("margin sum:", margin_sum)


# transpose = []

# for j in range(c):
     
#     val = []

#     for i in range(r):
#         val.append(num[i][j])

#     transpose.append(val)


# for i in range(len(transpose)):

#     for j in range(len(transpose[i])):
#         print(transpose[i][j], end=" ")

#     print()












# # merge and sort two list


# list1 = [1, 2, 3, 4, 5]

# list2 = [4, 5, 6, 7, 8]

# list3 = list1 + list2

# print(list3)

# list3.sort()

# print("after sort in accending:")
# print(list3)

# list3.sort(reverse=True)

# print("decending order:")
# print(list3)

# unq = []

# for x in list3:
#     if x not in unq:
#         unq.append(x)

# print("after removing duplicate:")
# print(unq)

# common_ele = []

# for x in list1:
#     if x in list2 and x not in common_ele:
#         common_ele.append(x)

# print("Common elements:")
# print(common_ele)

# unq_ele = []

# for x in list1:
#     if x not in list2 and x not in unq_ele:
#         unq_ele.append(x)

# for x in list2:
#     if x not in list1 and x not in unq_ele:
#         unq_ele.append(x)

# print("appears only one of them")
# print(unq_ele)











# student marks management system


n = int(input("number of students: "))

name = []
mark = []

failed = 0

for i in range(n):
    nm = input("name: ")
    name.append(nm)

    mrk = []
    for j in range(3):
        mk = int(input("mark: "))
        mrk.append(mk)

    flag = False
    for mk in mrk:
        if mk < 33:
            flag = True
    
    if flag:
        failed += 1

    mark.append(mrk)

total = []

avg = []

for i in range(n):
    total.append(sum(mark[i]))
    avg.append(total[i]/3)



print("highest total: ", max(total))

print("lowest total: ", min(total))

print("class average: ", sum(total)/n)

print("passed: ", n - failed)

print("failed: ", failed)

