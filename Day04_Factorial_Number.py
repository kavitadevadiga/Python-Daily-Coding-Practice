# Program to find the factorial of a number

# Get a number from the user
num = int(input("Enter a number: "))

# Initialize factorial with 1
fact = 1

# Check whether the number is negative
if num < 0:
    print("Factorial is not possible for negative numbers")

else:
    # Calculate factorial using for loop
    for i in range(1, num + 1):

        # Multiply each number
        fact = fact * i

    # Display the factorial
    print("Factorial:", fact)

OUTPUT1
==========
Enter a number: 5
Factorial: 120

OUTPUT2
===========
Enter a number: 0
Factorial: 1


Concepts Learned
********************
For loop
If-else condition
Variables
Multiplication operator (*)
Range function (range())
Factorial logic

