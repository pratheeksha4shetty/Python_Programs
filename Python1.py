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


# Write a Python program to reverse the given number
number = 12345
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
print("Reverse number:", reverse)

# Write a Python program to check whether a given number is a palindrome or not.
number = 121
original = number
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
if original == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")


# Write a Python program to find the factorial of a given number.
number = 5
fact = 1
i = 1
while i <= number:
    fact = fact * i
    i = i + 1
print("Factorial:", fact)

# Write a Python program to print the Fibonacci series up to a given number of terms.
# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
n = 10
a = 0
b = 1
i = 1
while i <= n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    i = i + 1

# Write a Python program to check whether a given number is a perfect number or not.
# A perfect number is a number whose sum of proper divisors (excluding the number itself) is equal to the original number.
# Example: 6
# Divisors of 6: 1, 2, 3
# \[
# 1+2+3=6
# \]
# Therefore, 6 is a perfect number.
# Other examples: 28, 496, 8128.
number = 6
total = 0
i = 1
while i < number:
    if number % i == 0:
        total = total + i
    i = i + 1
if total == number:
    print("Perfect number")
else:
    print("Not a perfect number")

# Write a Python program to check whether a given number is a Strong Number or not.
# Example: 145
# Digits: 1, 4, 5
# 1!+4!+5!=1+24+120=145
number = 145
original = number
total = 0
while number > 0:
    digit = number % 10
    fact = 1
    i = 1
    while i <= digit:
        fact = fact * i
        i = i + 1
    total = total + fact
    number = number // 10
if total == original:
    print("Strong number")
else:
    print("Not a strong number")

# Write a Python program to print all prime numbers between 1 and 50.
# A prime number is a number that has exactly two factors:
# 1. 1
# 2. The number itself.
# Examples: 2, 3, 5, 7, 11, 13, 17, 19.

start = 1
end = 50
while start <= end:
    count = 0
    i = 1
    while i <= start:
        if start % i == 0:
            count = count + 1
        i = i + 1
    if count == 2:
        print(start, end=" ")
    start = start + 1

# Write a Python program to find the GCD (Greatest Common Divisor) of two numbers.
# GCD is the greatest number that divides two given numbers without leaving a remainder.
# Example:
# Numbers: 12 and 18
# - Factors of 12: 1, 2, 3, 4, 6, 12
# - Factors of 18: 1, 2, 3, 6, 9, 18
# - Common factors: 1, 2, 3, 6
# Therefore, GCD = 6.
num1 = 12
num2 = 18
i = 1
gcd = 0

while i <= num1 and i <= num2:
    if num1 % i == 0 and num2 % i == 0:
        gcd = i
    i = i + 1
print("GCD:", gcd)

# Write a Python program to find the LCM (Least Common Multiple) of two numbers.
# LCM is the smallest positive number that is exactly divisible by both given numbers.
# Example:
# Numbers: 12 and 18
# - Multiples of 12: 12, 24, 36, 48, 60...
# - Multiples of 18: 18, 36, 54, 72...
# - Smallest common multiple = 36.
# Therefore, LCM = 36.
num1 = 12
num2 = 18
i = 1
while True:
    lcm = num1 * i
    if lcm % num2 == 0:
        break
    i = i + 1
print("LCM:", lcm)


# Write a Python program to find the largest digit in a given number.
# Example:
#Input: 58392
# Output: 9
number = 58392
largest = 0
while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    number = number // 10
print("Largest digit:", largest)


# Write a Python program to reverse a given string without using built-in reverse functions.
text = "Python"
reverse = ""
i = len(text) - 1
while i >= 0:
    reverse = reverse + text[i]
    i = i - 1
print("Reversed string:", reverse)


# Write a Python program to check whether a given string is a palindrome or not
text = "madam"
reverse = ""
i = len(text) - 1
while i >= 0:
    reverse = reverse + text[i]
    i = i - 1
if text == reverse:
    print("Palindrome string")
else:
    print("Not a palindrome string")


# Write a Python program to count the number of vowels and consonants in a given string.
text = "Python Programming"
vowels = 0
consonants = 0
i = 0
while i < len(text):
    ch = text[i].lower()
    if ch in "aeiou":
        vowels = vowels + 1
    elif ch >= 'a' and ch <= 'z':
        consonants = consonants + 1
    i = i + 1
print("Vowels:", vowels)
print("Consonants:", consonants)


# Write a Python program to count the total number of words in a given sentence.
text = "Python is easy to learn"
count = 1
i = 0
while i < len(text):
    if text[i] == " ":
        count = count + 1
    i = i + 1
print("Total words:", count)


# Write a Python program to find duplicate characters in a given string.
text = "programming"
i = 0
while i < len(text):
    count = 0
    j = 0
    while j < len(text):
        if text[i] == text[j]:
            count = count + 1
        j = j + 1
    if count > 1 and text.index(text[i]) == i:
        print(text[i], "appears", count, "times")
    i = i + 1


# Remove Duplicate Characters from a String
text = "programming"
result = ""
i = 0
while i < len(text):
    if text[i] not in result:
        result = result + text[i]
    i = i + 1
print("After removing duplicates:", result)


# Check Whether Two Strings Are Anagrams
# Two strings are called anagrams if they contain the same characters with the same frequency, but their order is different.

# Examples:
# - listen and silent → Anagram
# - race and care → Anagram
# - hello and world → Not anagram
str1 = "listen"
str2 = "silent"
if sorted(str1) == sorted(str2):
    print("Anagram strings")
else:
    print("Not anagram strings")


# Find the Frequency of Each Character in a String
text = "programming"
i = 0
while i < len(text):
    count = 0
    j = 0
    while j < len(text):
        if text[i] == text[j]:
            count = count + 1
        j = j + 1
    if text.index(text[i]) == i:
        print(text[i], ":", count)
    i = i + 1


# Find the Largest and Smallest Elements in a List
numbers = [25, 10, 45, 5, 30, 60]
largest = numbers[0]
smallest = numbers[0]
i = 0
while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]
    if numbers[i] < smallest:
        smallest = numbers[i]
    i = i + 1
print("Largest number:", largest)
print("Smallest number:", smallest)


# Find the Second Largest Element in a List
numbers = [10, 25, 45, 60, 30, 50]
largest = numbers[0]
second = None
i = 0
while i < len(numbers):
    if numbers[i] > largest:
        second = largest
        largest = numbers[i]
    elif numbers[i] != largest:
        if second is None or numbers[i] > second:
            second = numbers[i]
    i = i + 1
if second is not None:
    print("Second largest number:", second)
else:
    print("Second largest number does not exist")


# Remove Duplicate Elements from a List
numbers = [10, 20, 10, 30, 20, 40, 50]
result = []
i = 0
while i < len(numbers):
    if numbers[i] not in result:
        result.append(numbers[i])
    i = i + 1
print("List after removing duplicates:", result)


# Sort a List Without Using sort()
# Arrange list elements in ascending order (smallest to largest) without using Python's built-in sort() method
numbers = [40, 10, 30, 20, 50]
i = 0
while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] > numbers[j]:
            temp = numbers[i]
            numbers[i] = numbers[j]
            numbers[j] = temp
        j = j + 1
    i = i + 1
print("Sorted list:", numbers)


# Find the Sum of All Elements in a List
numbers = [10, 20, 30, 40, 50]
total = 0
i = 0
while i < len(numbers):
    total = total + numbers[i]
    i = i + 1
print("Sum of list elements:", total)


# Find the Average of Elements in a List
numbers = [10, 20, 30, 40, 50]
total = 0
i = 0
while i < len(numbers):
    total = total + numbers[i]
    i = i + 1
average = total / len(numbers)
print("Average:", average)


# Find Even and Odd Numbers in a List
numbers = [10, 15, 20, 25, 30, 35]
even = []
odd = []
i = 0
while i < len(numbers):
    if numbers[i] % 2 == 0:
        even.append(numbers[i])
    else:
        odd.append(numbers[i])
    i = i + 1
print("Even numbers:", even)
print("Odd numbers:", odd)


# Count Even and Odd Numbers in a List
numbers = [10, 15, 20, 25, 30, 35]
even_count = 0
odd_count = 0
i = 0
while i < len(numbers):
    if numbers[i] % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1
    i = i + 1
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)


# Find the Second Smallest Element in a List
numbers = [40, 10, 30, 20, 50]
smallest = float('inf')
second_smallest = float('inf')
i = 0
while i < len(numbers):
    if numbers[i] < smallest:
        second_smallest = smallest
        smallest = numbers[i]
    elif numbers[i] < second_smallest and numbers[i] != smallest:
        second_smallest = numbers[i]
    i = i + 1
print("Smallest number:", smallest)
print("Second smallest number:", second_smallest)


# Find Common Elements in Two Lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
common = []
i = 0
while i < len(list1):
    if list1[i] in list2 and list1[i] not in common:
        common.append(list1[i])
    i = i + 1
print("Common elements:", common)


# Merge Two Lists Without Using extend()
list1 = [10, 20, 30]
list2 = [40, 50, 60]
merged = []
i = 0
while i < len(list1):
    merged.append(list1[i])
    i = i + 1
i = 0
while i < len(list2):
    merged.append(list2[i])
    i = i + 1
print("Merged list:", merged)


# Move All Zeros to the End of a List
numbers = [0, 10, 0, 20, 30, 0, 40]
result = []
zero_count = 0
i = 0
while i < len(numbers):
    if numbers[i] == 0:
        zero_count = zero_count + 1
    else:
        result.append(numbers[i])
    i = i + 1
while zero_count > 0:
    result.append(0)
    zero_count = zero_count - 1
print("Updated list:", result)


# Find the Missing Number in a List
numbers = [1, 2, 3, 5, 6]
n = len(numbers) + 1
expected_sum = n * (n + 1) // 2
actual_sum = 0
i = 0
while i < len(numbers):
    actual_sum = actual_sum + numbers[i]
    i = i + 1
missing = expected_sum - actual_sum
print("Missing number:", missing)


# Find the Maximum Difference Between Two Elements in a List
numbers = [10, 25, 5, 40, 15]
smallest = numbers[0]
largest = numbers[0]
i = 1
while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]
    if numbers[i] < smallest:
        smallest = numbers[i]
    i = i + 1
difference = largest - smallest
print("Largest number:", largest)
print("Smallest number:", smallest)
print("Maximum difference:", difference)

# Rotate a List to the Right by One Position
numbers = [10, 20, 30, 40, 50]
last = numbers[-1]
i = len(numbers) - 1
while i > 0:
    numbers[i] = numbers[i - 1]
    i = i - 1
numbers[0] = last
print("Rotated list:", numbers)

# Rotate a List to the Left by One Position
numbers = [10, 20, 30, 40, 50]
first = numbers[0]
i = 0
while i < len(numbers) - 1:
    numbers[i] = numbers[i + 1]
    i = i + 1
numbers[-1] = first
print("Rotated list:", numbers)

# Find the Frequency of Each Element in a List
numbers = [10, 20, 10, 30, 20, 10]
visited = []
i = 0
while i < len(numbers):
    if numbers[i] not in visited:
        count = 0
        j = 0
        while j < len(numbers):
            if numbers[i] == numbers[j]:
                count = count + 1
            j = j + 1
        print(numbers[i], "appears", count, "times")
        visited.append(numbers[i])
    i = i + 1


# Find the Index of an Element in a List
numbers = [10, 20, 30, 40, 50]
target = 30
i = 0
found = False
while i < len(numbers):
    if numbers[i] == target:
        print("Element found at index:", i)
        found = True
        break
    i = i + 1
if found == False:
    print("Element not found")


# Check Whether a List Is a Palindrome
numbers = [1, 2, 3, 2, 1]
i = 0
j = len(numbers) - 1
is_palindrome = True
while i < j:
    if numbers[i] != numbers[j]:
        is_palindrome = False
        break
    i = i + 1
    j = j - 1
if is_palindrome:
    print("Palindrome list")
else:
    print("Not a palindrome list")


# Find the Difference Between Two Lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60]
difference = []
i = 0
while i < len(list1):
    if list1[i] not in list2:
        difference.append(list1[i])
    i = i + 1
print("Difference:", difference)


# Find the Product of All Elements in a List
numbers = [2, 3, 4, 5]
product = 1
i = 0
while i < len(numbers):
    product = product * numbers[i]
    i = i + 1
print("Product of list elements:", product)


# Find All Pairs in a List Whose Sum Equals a Target
numbers = [2, 4, 3, 5, 7, 8]
target = 10
i = 0
while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])
        j = j + 1
    i = i + 1

# Find the Intersection of Two Lists Without Duplicates
list1 = [10, 20, 20, 30, 40, 40]
list2 = [20, 30, 30, 50]
result = []
i = 0
while i < len(list1):
    if list1[i] in list2 and list1[i] not in result:
        result.append(list1[i])
    i = i + 1
print("Intersection:", result)

# Find the Union of Two Lists Without Duplicates
list1 = [10, 20, 30, 20]
list2 = [30, 40, 50, 40]
union = []
i = 0
while i < len(list1):
    if list1[i] not in union:
        union.append(list1[i])
    i = i + 1
i = 0
while i < len(list2):
    if list2[i] not in union:
        union.append(list2[i])
    i = i + 1
print("Union:", union)


# Find the Difference Between Adjacent Elements in a List
numbers = [10, 20, 35, 50, 70]
i = 0
while i < len(numbers) - 1:
    difference = numbers[i + 1] - numbers[i]
    print(difference)
    i = i + 1

# Find the Position of the Largest Element in a List
numbers = [15, 45, 10, 80, 25]
largest = numbers[0]
position = 0
i = 1
while i < len(numbers):
    if numbers[i] > largest:
        largest = numbers[i]
        position = i
    i = i + 1
print("Largest element:", largest)
print("Index position:", position)


# Find the Sum of Positive and Negative Numbers in a List
numbers = [10, -5, 20, -15, 30, -10]
positive_sum = 0
negative_sum = 0
i = 0
while i < len(numbers):
    if numbers[i] > 0:
        positive_sum = positive_sum + numbers[i]
    elif numbers[i] < 0:
        negative_sum = negative_sum + numbers[i]
    i = i + 1
print("Sum of positive numbers:", positive_sum)
print("Sum of negative numbers:", negative_sum)


# Separate Positive, Negative and Zero Numbers in a List
numbers = [10, -5, 0, 20, -15, 0, 30]
positive = []
negative = []
zeros = []
i = 0
while i < len(numbers):
    if numbers[i] > 0:
        positive.append(numbers[i])
    elif numbers[i] < 0:
        negative.append(numbers[i])
    else:
        zeros.append(numbers[i])
    i = i + 1
print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zeros:", zeros)


# Count Positive, Negative and Zero Numbers in a List
numbers = [10, -5, 0, 20, -15, 0, 30, -8]
positive_count = 0
negative_count = 0
zero_count = 0
i = 0
while i < len(numbers):
    if numbers[i] > 0:
        positive_count = positive_count + 1
    elif numbers[i] < 0:
        negative_count = negative_count + 1
    else:
        zero_count = zero_count + 1
    i = i + 1
print("Positive numbers:", positive_count)
print("Negative numbers:", negative_count)
print("Zeros:", zero_count)


# Find the First Repeating Element in a List
numbers = [10, 20, 30, 20, 40, 10]
i = 0
found = False
while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            print("First repeating element:", numbers[i])
            found = True
            break
        j = j + 1
    if found:
        break
    i = i + 1
if not found:
    print("No repeating element")


# Find the First Non-Repeating Element in a List
numbers = [10, 20, 30, 20, 40, 10, 50]
i = 0
while i < len(numbers):
    count = 0
    j = 0
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            count = count + 1
        j = j + 1
    if count == 1:
        print("First non-repeating element:", numbers[i])
        break
    i = i + 1


# Find the Second Most Repeated Element in a List
numbers = [10, 20, 10, 30, 20, 10, 40, 20, 50]
most_repeated = 0
second_repeated = 0
first_element = None
second_element = None
i = 0
while i < len(numbers):
    count = 0
    j = 0
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            count = count + 1
        j = j + 1
    if count > most_repeated:
        second_repeated = most_repeated
        second_element = first_element
        most_repeated = count
        first_element = numbers[i]
    elif count > second_repeated and numbers[i] != first_element:
        second_repeated = count
        second_element = numbers[i]
    i = i + 1
print("Most repeated element:", first_element)
print("Second most repeated element:", second_element)


# Find the Most Frequent Element in a List
numbers = [10, 20, 10, 30, 20, 10, 40, 10]
max_count = 0
most_frequent = None
i = 0
while i < len(numbers):
    count = 0
    j = 0
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            count = count + 1
        j = j + 1
    if count > max_count:
        max_count = count
        most_frequent = numbers[i]
    i = i + 1
print("Most frequent element:", most_frequent)
print("Frequency:", max_count) 

# Find the Second Largest Number in a List
numbers = [10, 25, 8, 45, 30]
largest = second_largest = float('-inf')
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print("Largest number:", largest)
print("Second largest number:", second_largest)

# Find the Second Smallest Number in a List
numbers = [25, 10, 45, 8, 30]
smallest = second_smallest = float('inf')
for num in numbers:
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num < second_smallest and num != smallest:
        second_smallest = num
print("Smallest number:", smallest)
print("Second smallest number:", second_smallest)

# Count Even and Odd Numbers in a List
numbers = [10, 15, 20, 25, 30, 35, 40]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)

# Remove Duplicate Elements from a List
numbers = [10, 20, 30, 20, 40, 10, 50, 30]
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
print("Original list:", numbers)
print("List after removing duplicates:", unique_numbers)

# Find Common Elements in Two Lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)
print("Common elements:", common)


# Find the Missing Number in a List
numbers = [1, 2, 3, 5, 6, 7, 8]
n = 8
total = n * (n + 1) // 2
list_sum = 0
for num in numbers:
    list_sum = list_sum + num
missing = total - list_sum
print("Missing number:", missing)


# Find the Frequency of Each Element in a List
numbers = [10, 20, 10, 30, 20, 10, 40, 30]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1
print("Element frequency:")
for key, value in frequency.items():
    print(key, ":", value)


# Separate Positive and Negative Numbers in a List
numbers = [10, -5, 0, 20, -15, 30, -8, 0]
positive = []
negative = []
zeros = []
for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)
    else:
        zeros.append(num)
print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zeros:", zeros)

# Reverse a List Without Using reverse()
numbers = [10, 20, 30, 40, 50]
reversed_list = []
for num in numbers:
    reversed_list.insert(0, num)
print("Original list:", numbers)
print("Reversed list:", reversed_list)

# Find the Sum of All Elements in a List Without Using sum()
numbers = [10, 20, 30, 40, 50]
total = 0
for num in numbers:
    total = total + num
print("Sum of all elements:", total)

# Find the Product of All Elements in a List
numbers = [2, 3, 4, 5]
product = 1
for num in numbers:
    product = product * num
print("Product of all elements:", product)

# Move All Zeros to the End of a List
numbers = [0, 10, 0, 20, 30, 0, 40]
result = []
for num in numbers:
    if num != 0:
        result.append(num)
zero_count = len(numbers) - len(result)
for i in range(zero_count):
    result.append(0)
print("Original list:", numbers)
print("Updated list:", result)

# Find the Largest Difference Between Two Elements in a List
numbers = [10, 45, 20, 80, 30, 5]
largest = numbers[0]
smallest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
difference = largest - smallest
print("Largest number:", largest)
print("Smallest number:", smallest)
print("Largest difference:", difference)

# Check Whether Two Lists Are Equal
list1 = [10, 20, 30, 40]
list2 = [10, 20, 30, 40]
if list1 == list2:
    print("Both lists are equal")
else:
    print("Both lists are not equal")

# Find the Index of an Element Without Using index()
numbers = [10, 20, 30, 40, 50]
search = 30
found = False
for i in range(len(numbers)):
    if numbers[i] == search:
        print("Element found at index:", i)
        found = True
        break
if not found:
    print("Element not found")

# Rotate a List to the Left by One Position
numbers = [10, 20, 30, 40, 50]
first = numbers[0]
for i in range(len(numbers) - 1):
    numbers[i] = numbers[i + 1]
numbers[-1] = first
print("Rotated list:", numbers)


# Rotate a List to the Right by One Position
numbers = [10, 20, 30, 40, 50]
last = numbers[-1]
for i in range(len(numbers) - 1, 0, -1):
    numbers[i] = numbers[i - 1]
numbers[0] = last
print("Rotated list:", numbers)

# Merge Two Lists Without Using extend()
list1 = [10, 20, 30]
list2 = [40, 50, 60]
merged_list = []
for num in list1:
    merged_list.append(num)
for num in list2:
    merged_list.append(num)
print("First list:", list1)
print("Second list:", list2)
print("Merged list:", merged_list)