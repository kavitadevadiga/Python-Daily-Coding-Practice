# Get a number from the user
num = int(input("Enter a number: "))

# Initialize sum to 0
total = 0

# Calculate the sum of digits
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

# Display the result
print("Sum of digits:", total)


OUTPUT 
==========
Enter a number: 1234
Sum of digits: 10


Explanation
============
% 10 gets the last digit.
total + digit adds the digit to the sum.
// 10 removes the last digit.
The loop continues until the number becomes 0.
  
Concepts learned
=================
while loop
Modulus operator (%)
Floor division (//)
Variables and addition
