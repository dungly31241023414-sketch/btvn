#. Write a  Python program to calculate the length of a string.
string=input("enter string:")
length=len(string)
print(length)
# Write a Python program to count the number of characters (character frequency) in a string.
#Sample String : google.com'
#Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
stringg= "google.com"
char_fre= {}
for char in stringg:
    if char in char_fre:
        char_fre[char]+=1
    else:
        char_fre[char]=1
print("character frequency",char_fre)
# 3. Write a  Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
# Sample String : 'w3'
# Expected Result : 'w3w3'
# Sample String : ' w'
# Expected Result : Empty String
stringgg =input("enter stringgg:")
if len(stringgg)<2:
    print("string is empty")
elif len(stringgg)==2 :
    print(stringgg[:2]*2)
else :
    print(stringgg[:2] + stringgg[-2:])
#  Write a  Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'
s=input('enter string:')
first_char= s[0]
modified = s.replace(first_char, '$')
result = first_char + modified[1:]
print(result)
# 5. Write a  Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
# Sample String : 'abc', 'xyz'
# Expected Result : 'xyc abz'
s1=input("string 1:")
s2=input("string 2:")
new_s1 = s2[:2]+s1[2:]
new_s2 = s1[:2]+s2[2:]
result=new_s1+" "+new_s2
print("result:", result)
# Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
s=input("Nhập chuỗi: ")
if len(s)<3:
    result=s
elif s.endswith("ing"):
    result=s+"ly"
else:
    result=s+"ing"
print("Kết quả:",result)
# Write a  Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
# Sample String : 'The lyrics is not that poor!'
# 'The lyrics is poor!'
# Expected Result : 'The lyrics is good!'
# 'The lyrics is poor!'
s=input("Nhập chuỗi: ")
not_pos=s.find("not")
poor_pos=s.find("poor")
if not_pos!=-1 and poor_pos!=-1 and not_pos<poor_pos:
    result=s[:not_pos]+"good"+s[poor_pos+4:]
else:
    result=s
print("Kết quả:",result)
#  Write a  Python function that takes a list of words and return the longest word and the length
# of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
words=["PHP","Exercises","Backend"]
longest=max(words,key=len)
length=len(longest)
print("Longest word:",longest)
print("Length of the longest word:",length)
# Write a Python program to remove the nth index character from a nonempty string.
s=input("Nhập chuỗi: ")
n=int(input("Nhập vị trí cần xóa (bắt đầu từ 0): "))
result=s[:n]+s[n+1:]
print("Kết quả:",result)
# . Write a  Python program to change a given string to a newly string where the first and last
# chars have been exchanged.
s=input("Nhập chuỗi: ")
if len(s) <= 1:
    result = s
else:
    result = s[-1] + s[1:-1] + s[0]
print("Kết quả:", result)
# 11. Write a Python program to remove characters that have odd index values in a given string.
s=input("Nhập chuỗi: ")
result = s[0::2]
print("Kết quả:", result)
# Write a Python program to count the occurrences of each word in a given sentence.
s=input("Nhập câu: ")
words=s.split()
counts={}
for w in words:
    counts[w]=counts.get(w,0)+1
for k,v in counts.items():
    print(k,":",v)
#  Write a  Python  script that takes input from the user and displays that input back in upper
# and lower cases.
s=input("Nhập chuỗi: ")
print("In hoa:",s.upper())
print("In thường:",s.lower())
# Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
s=input("Nhập danh sách từ, cách nhau bởi dấu phẩy: ")
words=[w.strip() for w in s.split(",")]
distinct=sorted(set(words))
print(",".join(distinct))
#  Write a  Python function to create an HTML string with tags around the word(s).
# Sample function and result :
# add_tags('i', 'Python') -> '<i>Python</i>'
# add_tags('b', 'Python Tutorial') -> '<b>Python Tutorial </b>'
wrapper="[[]]"
word="Python"
mid=len(wrapper)//2
result=wrapper[:mid]+word+wrapper[mid:]
print(result)
wrapper="{{}}"
word="PHP"
mid=len(wrapper)//2
result=wrapper[:mid]+word+wrapper[mid:]
print(result)
#  Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
s=input("Nhập chuỗi (ít nhất 2 ký tự): ")
if len(s) >= 2:
    last2=s[-2:]
    result=last2*4
    print("Kết quả:",result)
else:
    print("Chuỗi quá ngắn!")
# Write a  Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
s=input("Nhập chuỗi: ")
if len(s)<3:
    result=s
else:
    result=s[:3]
print("Kết quả:",result)
#  Write a Python program to get the last part of a string before a specified character.
# https://www.w3resource.com/python-exercises
# https://www.w3resource.com/python
s=input("Nhập chuỗi: ")
c=input("Nhập ký tự hoặc chuỗi phân tách: ")
pos=s.rfind(c)
result=s[pos + len(c):] if pos != -1 else s
print("Kết quả:", result)
#  Write a  Python function to reverse a string if its length is a multiple of 4.
s=input("Nhập chuỗi: ")
if len(s)%4==0:
    result=s[::-1]   # đảo ngược chuỗi
else:
    result=s
print("Kết quả:",result)
#  Write a Python function to convert a given string to all uppercase if it contains at least 2
# uppercase characters in the first 4 characters.
s=input("Nhập chuỗi: ")
first4=s[:4]                    # lấy 4 ký tự đầu
count=sum(1 for ch in first4 if ch.isupper())  # đếm chữ hoa
if count>=2:
    result=s.upper()
else:
    result=s
print("Kết quả:",result)
# .Write a  Python program to sort a string lexicographically.
s=input("Nhập chuỗi: ")
result="".join(sorted(s))
print("Kết quả:",result)
# Write a Python program to remove a newline in Python.
s="Hello\n"
result=s.strip()
print(result)
# Write a Python program to check whether a string starts with specified characters.
s=input("Nhập chuỗi: ")
prefix=input("Nhập ký tự hoặc chuỗi cần kiểm tra: ")
if s.startswith(prefix):
    print("Chuỗi bắt đầu bằng:",prefix)
else:
    print("Chuỗi KHÔNG bắt đầu bằng:",prefix)
#  Write a Python program to create a Caesar encryption.
# Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's
# code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a
# type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed
# number of positions down the alphabet. For example, with a left shift of 3, D would be replaced
# by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his
# private correspondence.  Write a Python program to create a Caesar encryption.
# Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's
# code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a
# type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed
# number of positions down the alphabet. For example, with a left shift of 3, D would be replaced
# by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his
# private correspondence.
text=input("Nhập chuỗi : ")
shift=int(input("Nhập số : "))
result=""
for ch in text:
    if ch.isalpha():
        base=65 if ch.isupper() else 97
        result+=chr((ord(ch)-base+shift)%26+base)
    else:
        result+=ch
print("Chuỗi sau khi mã hóa Caesar:",result)
#  Write a  Python program to display formatted text (width=50) as output.
import textwrap
s = """Python is a widely used high-level programming language for general-purpose programming, created by Guido van Rossum and first released in 1991."""
print(textwrap.fill(s, width=50))
#  Write a  Python program to remove existing indentation from all of the lines in a given text.
import textwrap
text = """
        Python is a widely used high-level programming language.
            It was created by Guido van Rossum.
        First released in 1991.
"""
print("Trước khi bỏ thụt lề:\n", text)
print("Sau khi bỏ thụt lề:\n", textwrap.dedent(text))
#  Write a Python program to add prefix text to all of the lines in a string.
import textwrap
text = """Python is powerful.
It is easy to learn.
It is widely used."""
prefixed = textwrap.indent(text, prefix=">>> ")
print(prefixed)
# Write a Python program to set the indentation of the first line.
text = """Python is a powerful programming language.
It is easy to learn and widely used in many fields."""
lines = text.splitlines()
lines[0] = "    " + lines[0]
result = "\n".join(lines)
print(result)
# Write a Python program to print the following numbers up to 2 decimal places.
numbers = [3.14159, 2.71828, 1.23456, 10.98765]
for n in numbers:
    print(format(n, ".2f"))
# Write a Python program to print the following numbers up to 2 decimal places with a sign.
numbers = [3.14159, -2.71828, 0, 10.98765]
for n in numbers:
    print(format(n,"+.2f"))
# Write a Python program to print the following positive and negative numbers with no
# decimal places.
numbers = [3.14159, -2.71828, 0, 10.98765, -7.5]
for n in numbers:
    print(format(n, "+.0f"))
#  Write a  Python program to print the following integers with zeros to the left of the specified
# width.
numbers = [5, 50, 500, 1234]
for n in numbers:
    print(format(n, "05d"))
#  Write a  Python program to print the following integers with '*' to the right of the specified
# width.
numbers = [5, 50, 500, 1234]
for n in numbers:
    print(str(n).ljust(6, '*'))
#  Write a Python program to display a number with a comma separator.
numbers = [1000, 1000000, 1234567890]
for n in numbers:
    print(format(n, ","))
#  Write a Python program to format a number with a percentage.
numbers = [0.25, 0.5, 0.1234, 1]
for n in numbers:
    print(format(n, ".2%"))
#  Write a Python program to display a number in left, right, and center aligned with a width of
# 10.
numbers = [22, 4567, 123456]
for n in numbers:
    print("Left aligned  :", str(n).ljust(10))
    print("Right aligned :", str(n).rjust(10))
    print("Center aligned:", str(n).center(10))
    print("-" * 25)
# Write a Python program to count occurrences of a substring in a string.
text = "Python is fun. Python is powerful. I love Python!"
substring = "Python"
count = text.count(substring)
print(f"The substring '{substring}' appears {count} times.")
#  Write a  Python program to reverse a string.
text = "Python"
reversed_text = text[::-1]
print("Original string:", text)
print("Reversed string:", reversed_text)
#  Write a Python program to reverse words in a string.
text = "Python is fun"
reversed_words = " ".join(text.split()[::-1])
print("Original string:", text)
print("Reversed words :", reversed_words)
# . Write a  Python program to strip a set of characters from a string.
text = "abcPython Programmingcba"
stripped = text.strip("abc")
print("Original string:", text)
print("Stripped string:", stripped)
# Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2
text = "thequickbrownfoxjumpsoverthelazydog"
char_count = {}
for ch in text:
    char_count[ch] = char_count.get(ch, 0) + 1
for ch, count in char_count.items():
    if count > 1:
        print(ch, count)
#  Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3
length = 34.5
width = 36.4
area = length * width
import math
radius = 7
height = 8.15
volume = math.pi * radius**2 * height
print("The area of the rectangle ".format(area))
print("The volume of the cylinder ".format(volume))
#  Write a  Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2 - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9
string = "w3resource"
for index, char in enumerate(string):
    print(f"Current character {char} position at {index}")
# Write a  Python program to check whether a string contains all letters of the alphabet.
import string
text = "The quick brown fox jumps over the lazy dog"
alphabet = set(string.ascii_lowercase)
if set(text.lower()) >= alphabet:
    print("The string contains all the letters of the alphabet.")
else:
    print("The string does not contain all the letters of the alphabet.")
# Write a Python program to convert a given string into a list of words.
# Sample Output:
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
text = "The quick brown fox jumps over the lazy dog."
words = text.split()
print(words)
# Write a  Python program to lowercase the first n characters in a string.
text = "PYTHON PROGRAMMING"
n=6
result = text[:n].lower() + text[n:]
print("Original string:", text)
print("Modified string:", result)
# Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23"
# Expected Output: "32,054.23"
text = "32.054,23"
temp = text.replace('.', '@')
temp = temp.replace(',', '.')
result = temp.replace('@', ',')
print("Original string:", text)
print("Modified string:", result)
# Write a Python program to count and display vowels in text.
text = input("Enter text: ")
vowels = "aeiouAEIOU"
count = 0
print("Vowels in the text:")
for ch in text:
    if ch in vowels:
        print(ch, end=" ")
        count += 1
print("\nTotal number of vowels:", count)
#  Write a Python program to split a string on the last occurrence of the delimiter.
text = input("Enter text: ")
delimiter = input("Enter delimiter: ")
parts = text.rsplit(delimiter, 1)
print("Result:", parts)

