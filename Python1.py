# Write a Python program to identify duplicate values in a list.
numbers = [10, 20, 30, 20, 40, 10, 50, 30]
duplicates = []
for num in numbers:
    if numbers.count(num) > 1:
        if num not in duplicates:
            duplicates.append(num)
print("Original List:", numbers)
print("Duplicate Elements:", duplicates)

# Write a Python program to find duplicate names in this list:
names = ["Ram", "Sam", "John", "Ram", "Priya", "Sam"]
duplicates=[]
for num in names:
    if names.count(num)>1:
        if num not in duplicates:
            duplicates.append(num)
print("original value:",names)
print("repeted names:",duplicates)

# Find the largest number in a list
numbers = [45, 12, 89, 34, 100, 67]
largest=numbers[0]
for num in numbers:
    if num>largest:
        largest=num
print("largest number:",largest)

# Find the smallest number in a list
numbers = [45, 12, 89, 34, 100, 67]
smallest=numbers[0]
for num in numbers:
    if num<smallest:
       smallest=num
print("smallest number:",smallest)

# Write a Python program to count even and odd numbers in a list.
numbers = [10, 15, 20, 25, 30, 35, 40]
Even = []
Odd = []
for num in numbers:
    if num % 2 == 0:
        Even.append(num)
    else:
        Odd.append(num)
print("Even numbers:", Even)
print("Odd numbers:", Odd)
print("Even count:", len(Even))
print("Odd count:", len(Odd))

# rev string
name = "Python"
rev = ""
for var in name:
    rev = var + rev
print("Original string:", name)
print("Reversed string:", rev)

# vowels and consonant
name = "automation"
vowels=""
consonent=""
for char in name:
    if char in 'aeiou':
        vowels=vowels+char
    else:
        consonent=consonent+char
print("vowels character:",vowels)
print("consonent character:",consonent)

# string uppercase and lowercase letters
name = "PyThOnAutomation"
upper=""
lower=""
for char in name:
    if char.isupper():
        upper=upper+char
    elif char.islower():
        lower=lower+char
    else:
        print("numbers")
print("upper letter:",upper)
print("lower letter:",lower)

# count
name = "PyThOnAutomation"
upper = 0
lower = 0
for char in name:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
print("Uppercase:", upper)
print("Lowercase:", lower)

# Write a Python program to count digits and alphabets in a string.
data = "Python123Testing45"
digit=0
alpha=0
for char in data:
    if char.isdigit():
        digit=digit+1
    elif char.isalpha():
        alpha=alpha+1
print("digits:",digit)
print("alphabets:",alpha)

# remove duplicate
name = "programming"
res = ""
for char in name:
    if char not in res:
        res = res + char
print("non repetitive character:", res)

# frequency(count)of the characters
name = "programming"
res = ""
for char in name:
    if char not in res:
        count = name.count(char)
        print(char, "=", count)
        res = res + char

name = "banana"
res=""
for char in name:
    if char not in res:
        count=name.count(char)
        print(char,"=",count)
        res=res+char

# First non-repetative character
name = "programming"
for char in name:
    if name.count(char)==1:
        print("first non-repetative character:",char)
        break

# First Repetating character
name = "programming"
for char in name:
    if name.count(char)>1:
        print("first repetative character:",char)
        break

name = "hello"
for char in name:
    if name.count(char)>1:
        print("first repetative character:",char)
        break

# reverse a number
number = 12345
rev=0
while number>0:
    digits=number%10
    rev=rev*10+digits
    number=number//10
print("reverse number=:",rev)

number = 9876
rev=0
while number>0:
    digits=number%10
    rev=rev*10+digits
    number=number//10
print("reversed number:",rev)

# palindrome number(121,1331,12321)
number = 9876
original=number
rev=0
while number>0:
    digits=number%10
    rev=rev*10+digits
    number=number//10
print("reversed number:",rev)
if original==rev:
    print("palindrome number")
else:
    print("not a palindrome number")


# total sum of the digits
number=12345
total=0
while number>0:
    digits=number%10
    total=total+digits
    number=number//10
print("total sum of digits:",total)


number = 9876
total=0
while number>0:
    digit=number%10
    total=total+digit
    number=number//10
print("sum of the digits:",total)

# Count the Number of Digits
number = 9876
count=0
while number>0:
    count=count+1
    number=number//10
print("the count of the given number:",count)

number = 123456789
count=0
while number>0:
    count=count+1
    number=number//10
print("the count of the given number:",count)


# Armstrong Number(An Armstrong number is a number equal to the sum of its digits raised to the power of the number of digits.
# ("1^3 + 5^3 + 3^3 = 153")
number = 123
original = number
total = 0
count = 0
temp = number
while temp > 0:
    count = count + 1
    temp = temp // 10
temp = number
while temp > 0:
    digit = temp % 10
    total = total + digit ** count
    temp = temp // 10
if original == total:
    print("Armstrong number")
else:
    print("Not an Armstrong number")

# Check Prime Number
# A Prime Number is a number that is divisible only by 1 and itself.
# Examples:
# - 2 → Prime
# - 3 → Prime
# - 5 → Prime
# - 7 → Prime
# - 9 → Not Prime (divisible by 1, 3 and 9)
number = 7
count = 0
i = 1
while i <= number:
    if number % i == 0:
        count = count + 1
    i = i + 1
if count == 2:
    print("Prime number")
else:
    print("Not a prime number")

 # Reverse a Number
number = 12345
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
print("Reversed number:", reverse)