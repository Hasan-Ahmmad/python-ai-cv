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


# sentence = input("Enter the sentence: ")

# word = sentence.split()

# for i in word:
#     print(i)

# max_word = min_word = word[0]

# for i in word:
#     if len(i) > len(max_word):
#         max_word = i

#     if len(i) < len(min_word):
#         min_word = i

# print("Number of words:", len(word))

# print("Longest word:", max_word)

# print("Shortest word:", min_word)

# print("printing reverse order:")

# # for i in range(len(word)-1, -1, -1):
# #     print(word[i])

# # for i in word[::-1]:
# #     print(i)

# for i in reversed(word):
#     print(i)









## username and password validator


# while True:

#     name = input("username: ")

#     name_valid = True

#     if len(name) < 5:
#         print("username must have more than 5 char")
#         name_valid = False

#     if " " in name:
#         print("username can not contain space")
#         name_valid = False

#     for ch in name:
#         if not (ch.isalnum() or ch == "_"):
#             print("Can contain only underscore or letter or digit")
#             name_valid = False
#             break

#     if name_valid:
#         print("username is valid")
#         break
#     else:
#         print("enter the username again: ")


# j = 5

# while j:

#     j -= 1

#     password = input("enter password: ")

#     pass_valid = True

#     if len(password)<8:
#         print("password have to be at least 8 char")
#         pass_valid = False

#     has_upper = False
#     has_lower = False
#     has_digit = False
#     has_special = False
#     accepted = False

#     for ch in password:
#         if ch.isupper():
#             has_upper = True
#         elif ch.islower():
#             has_lower = True
#         elif ch.isdigit():
#             has_digit = True
#         else:
#             has_special = True

#     if not has_upper:
#         print("Password have to at least one upper case")
#         pass_valid = False

#     if not has_lower:
#         print("password have to at least one lower case")
#         pass_valid = False

#     if not has_digit:
#         print("password have to at least one digit")
#         pass_valid = False

#     if not has_special:
#         print("password have to at least one special char")
#         pass_valid  = False

#     if pass_valid:
#         print("Password is valid")
#         accepted = True
#         break
#     else:
#         if j > 0:
#             print("enter password again: ")
    

# if not accepted:
#     print("too many wrong attempt, try again later")









# # replacing word in sentence


# sentence = input("enter the sentence: ")

# word = input("enter searching word: ")

# sub = input("enter replacement word: ")

# if word in sentence:
#     print(word, "exist in the sentence")

# cnt = sentence.lower().count(word.lower())
# print("occurence:", cnt)

# print("first occurence position: ",sentence.find(word))

# original = sentence

# print("orignal sentence: ")
# print(original)

# sentence = sentence.replace(word, sub)

# print("after repalcing: ")
# print(sentence)









# text formatting 


sentence = input("enter the sentence: ")

sentence = " ".join(sentence.split()).title()

print(sentence)

print("uppercase: ", sentence.upper())

print("lowercase: ", sentence.lower())

cheak = input("enter the word for cheak: ")

if sentence.lower().startswith(cheak.lower()):
    print('Sentence start with:', cheak)
else:
    print("Sentence dont start with, ", cheak)

if sentence.lower().endswith(cheak.lower()):
    print("sentence end with, ", cheak)
else:
    print("Sentence dont end with, ", cheak)



