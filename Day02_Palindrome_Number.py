# Program to check whether a number is palindrome or not

# Get a number from the user
num = int(input("Enter a number: "))

# Store the original number
temp = num

# Initialize reverse with 0
reverse = 0

# Reverse the number using while loop
while num > 0:

    # Get the last digit
    digit = num % 10

    # Add the digit to the reversed number
    reverse = reverse * 10 + digit

    # Remove the last digit
    num = num // 10

# Compare original number with reversed number
if temp == reverse:
    print("Palindrome number")
else:
    print("Not a palindrome number")

***************************************************************************
Output 

Enter a number: 123
Not a palindrome number

Enter a number: 123
Not a palindrome number


CONCEPT LEARNED 
--------------------------------------
while loop – To repeat statements.
if-else condition – To check whether numbers are equal.
Modulus (%) operator – To get the last digit.
Floor division (//) – To remove the last digit.
Variables – To store the original and reversed numbers.
Number reversal logic – To reverse a given number.





