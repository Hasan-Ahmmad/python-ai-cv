# frequency of string

s = input("enter the string: ")

fre = {}

s = s.lower().replace(" ", "")

for ch in s:

    if ch not in fre:
        fre[ch] = 1
    else:
        fre[ch] += 1



for ch in fre:
    print(ch, "=", fre[ch])


max_fre = max(fre.values())

min_fre = min(fre.values())

for ch in fre:
    if fre[ch] == min_fre:
        print(ch, "has less frequency with: ", min_fre)
        break

for ch in fre:
    if fre[ch] == max_fre:
        print(ch, "has most frequency with:", max_fre)
        break






    