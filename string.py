# string operation on sentece

# a = input("Enter a sentece: ")

# a = a.strip().lower()

# word = a.split()

# cnt1 = len(word)

# a = a.replace(" ","")

# cnt2 = len(a)

# longest = word[0]

# for x in word:
#     if len(x) > len(longest):
#         longest = x

# print(a)

# print("Number of word:", cnt1)

# print("Number of character:", cnt2)

# print("Longest word:", longest)






# substring operation

# a = input("Enter the string: ")

# L = int(input("first integer:"))

# R = int(input("Seconf integer:"))

# b = a[L:R]

# print("substring from l to r:", b)

# print("first three char:", a[:3])

# print('last three char:', a[-3:])

# c = a[::-1]

# print("reverse string:", c)

# d = a[::2]

# print(d)






# text analyzer

# a = input("Enter the sentence: ")

# print("Number of char including space:", len(a))

# word = a.split()

# print("Number of word:", len(word))


# dgt = low = high = vowel = consonant = space = 0

# for i in range(len(a)):

#     if a[i].isdigit():
#         dgt += 1
    
#     elif a[i].islower():
#         low += 1
#         if a[i] in 'aeiou':
#             vowel += 1
#         else:
#             consonant += 1
#     elif a[i].isupper():
#         high += 1   
#         if a[i].lower() in 'aeiou':
#             vowel += 1
#         else:
#             consonant += 1  
#     elif a[i] == " ":
#         space += 1

# a = a.replace(" ", "")

# print("number of char excluding space:", len(a))

# print("Number of digit:", dgt)

# print("Number of vowel:", vowel)

# print("Number of consonant:", consonant)

# print("Upper case letter: ", high)

# print("Lower case letter:", low)

# print("Number of sapce:", space)







# reverse and palindrome cheak

# s = input("Enter the string: ")

# slice_reverse = s[::-1]

# print("string reverse using slicing:", slice_reverse)

# loop_reverse = ""

# for i in range(len(s)-1, -1, -1):
#     loop_reverse += s[i]

# print("reverse using loop:", loop_reverse)

# cpy = s.lower().replace(" ", "")

# flag = True

# for i in range(len(cpy)//2):
#     if cpy[i] != cpy[len(cpy)-1-i]:
#         flag = False
#         break

# if flag:
#     print(s, ", is a palindrome")
# else:
#     print(s, ", is not a palindrome")    








# character frequency counting

# s = input("enter the string: ")

# s = s.lower().replace(" ", "")

# fre = [0] * 26

# for i in range(len(s)):

#     if s[i].isalpha():

#         index = ord(s[i]) - ord('a')
#         fre[index] += 1 

# for i in range(26):

#     if fre[i] > 0:

#         ch = chr(i + ord('a'))

#         print(ch, "=", fre[i])

# max_fre = 0
# max_char = ""

# min_fre = float('inf')
# min_char = ""

# for i in range(26):
#     if max_fre < fre[i]:
#         max_fre = fre[i]
#         max_char = chr(i + ord('a'))

#     if fre[i] > 0 and min_fre >= fre[i]:
#         min_fre = fre[i]
#         min_char = chr(i + ord('a'))


# print(max_char, "has maximum frequency with:", max_fre)

# print(min_char, "has minimum frequency with:", min_fre)









# word manipulation

sentence = input("Enter the sentence: ")

word = sentence.split()

for i in word:
    print(i)

max_word = min_word = word[0]

for i in word:
    if len(i) > len(max_word):
        max_word = i

    if len(i) < len(min_word):
        min_word = i

print("Number of words:", len(word))

print("Longest word:", max_word)

print("Shortest word:", min_word)

print("printing reverse order:")

# for i in range(len(word)-1, -1, -1):
#     print(word[i])

# for i in word[::-1]:
#     print(i)

for i in reversed(word):
    print(i)





