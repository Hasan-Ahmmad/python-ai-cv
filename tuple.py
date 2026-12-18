# tuple analyzer

num = []

for i in range(10):
    nm = int(input())
    num.append(nm)

num = tuple(num)

print(num)

print("length:", len(num))

print("first:", num[0])

print("last:", num[-1])

print("max:", max(num))

print("min:", min(num))

print("sum:", sum(num))

print("avg:", sum(num)/len(sum))

cnt_even = cnt_odd = 0

for x in num:
    if x % 2 == 0:
        cnt_even += 1
    else:
        cnt_odd += 1

print("even:", cnt_even)

print("odd:", cnt_odd)