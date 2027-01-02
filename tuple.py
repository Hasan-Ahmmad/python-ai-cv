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
    










# # tuple modification

# num = (10, 20, 30, 40, 50)

# num = list(num)

# num[1] = 100
# num[-1] = 500
# num.insert(2,25)
# num.remove(30)

# num = tuple(num)

# print(num)










# # nested tuple analyzer

# student =(
#     ("Rahim", 85, 90),
#     ("Karim", 78, 88),
#     ("Sakib", 92, 95),
#     ("Hasan", 80, 75)
# )

# mark = []
# avg = []

# for s in student:
#     name = s[0]
#     mk = s[1:]

#     mark.append(sum(mk))
#     avg.append(sum(mk)/len(mk))

#     print("student name:", name)
#     print("marks:", mk)
#     print("total mark:", sum(mk))
#     print("average:", sum(mk)/len(mk))
#     print()

    

# print("highest mark:", max(mark))
# print("highest mark got:", end=" ")
# print(student[mark.index(max(mark))][0])
# print()

# print("lowest mark:", min(mark))
# print("lowest mark got:", end=" ")
# print(student[mark.index(min(mark))][0])
# print()

# print("class average:", sum(avg)/len(student))











# # merge & compare tuple

# A = (1, 2, 3, 4, 5, 6)
# B = (4, 5, 6, 7, 8, 9)

# C = A + B
# print(C)

# unq = []
# for i in C:
#     if i not in unq:
#         unq.append(i)

# unq = tuple(unq)
# print("all unique elements:")
# print(unq)

# print("Common element:")
# for i in A:
#     if i in B:
#         print(i, end=", ")

# print()


# print("element only in A:")
# for i in A:
#     if i not in B:
#         print(i, end=", ")
# print()

# print("element only in B:")
# for i in B:
#     if i not in A:
#         print(i, end=", ")
# print()


# if set(A) == set(B):
#     print("both tuple have same elements")
# else:
#     print("both tuple dont have same elements")









# # sort tuple data

# data = (
#     ("Rahim", 85),
#     ("Karim", 92),
#     ("Sakib", 78),
#     ("Hasan", 88),
#     ("Nabil", 95)
# )

# acc = sorted(data, key=lambda x: x[1])

# print("assending order:")
# print(acc)

# dcc = sorted(data, key=lambda x: x[1], reverse=True)

# print("desending:")
# print(dcc)

# alp = sorted(data, key=lambda x: x[0])

# print("alphabetic order:")
# print(alp)

# print("second highest:", dcc[1][0], ":", dcc[1][1])

# for name, mark in data:
#     if mark > 85:
#         print(name, mark)

    










# # remove duplicate elements

# num = (2, 4, 2, 6, 8, 4, 10, 6, 12, 8)

# unq = {}

# for i in num:
#     if i not in unq:
#         unq[i] = 1
#     else:
#         unq[i] += 1

# print(tuple(unq))

# print("more than one appearence:")
# for i in unq:
#     if unq[i] > 1:
#         print(i, end=" ")
# print()

# print("frequency:")
# for i in unq:
#     print(i, ":", unq[i])











# matrix using nested tuples

matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

row_sum = [0]*len(matrix)
col_sum = [0]*len(matrix[0])

main_diag_sum = second_diag_sum = 0

max_val = float('-inf')
min_val = float('inf')

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end=" ")
        row_sum[i] += matrix[i][j]
        col_sum[j] += matrix[i][j]

        if i == j:
            main_diag_sum += matrix[i][j]
        if i+j == len(matrix)-1:
            second_diag_sum += matrix[i][j]
        
        if matrix[i][j] > max_val:
            max_val = matrix[i][j]
        if matrix[i][j] < min_val:
            min_val = matrix[i][j]
    print()


for i in range(len(col_sum)):
    print("sum of row", i+1,":", row_sum[i])
    print("sum of colomn", i+1,":", col_sum[i])


print("main diagonal sum:", main_diag_sum)
print("second diagonal sum:", second_diag_sum)

print("max value:", max_val)
print("min value:", min_val)