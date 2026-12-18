# Get a number from the user
num = int(input("Enter a number: "))

# Initialize sum to 0
total = 0

# Find the factors of the number
for i in range(1, num):
    if num % i == 0:
        total = total + i

# Check whether it is a perfect number
if total == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
  

OUTPUT 1
=========
Enter a number: 6
Perfect Number

OUTPUT 2
==========
Enter a number: 10
Not a Perfect Number

Explanation 
================
A Perfect Number is a number that is equal to the sum of its proper factors (excluding itself).
Example: 6
Factors of 6: 1, 2, 3
So, 6 is a Perfect Number.

Concepts learned
*************
For loop
If condition
Modulus operator (%)
Addition
Factors of a number
