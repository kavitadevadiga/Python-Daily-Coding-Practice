# Get a number from the user
num = int(input("Enter a number: "))

# Store the original number
original = num

# Initialize sum to 0
total = 0

# Calculate the sum of cubes of digits
while num > 0:
    digit = num % 10
    total = total + digit ** 3
    num = num // 10

# Check whether it is an Armstrong number
if original == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


Output 1
=========
Enter a number: 153
Armstrong Number

OUTPUT 2
=========
Enter a number: 123
Not an Armstrong Number


Explanation
=============
For example, 153:
% 10 gets the last digit.
** 3 calculates the cube of the digit.
// 10 removes the last digit.
Finally, we compare the sum with the original number.
  
Concepts learned
================{
While loop
Modulus (%)
Floor division (//)
Exponent (**)
If-else condition
