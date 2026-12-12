# Program to print Fibonacci series

# Get the number of terms from the user
n = int(input("Enter the number of terms: "))

# Initialize the first two numbers
a = 0
b = 1

# Check whether the number of terms is valid
if n <= 0:
    print("Please enter a positive number")
else:
    print("Fibonacci Series:")

    # Repeat for the given number of terms
    for i in range(n):

        # Print the current number
        print(a, end=" ")

        # Calculate the next number
        c = a + b

        # Update the values
        a = b
        b = c



OUTPUT 
=====================
Enter the number of terms: 7
Fibonacci Series:
0 1 1 2 3 5 8


Concept learned
=======================
 a = 0 – First number.
b = 1 – Second number.
for loop – Repeats the process.
c = a + b – Adds the previous two numbers.
a = b – Updates the first number.
b = c – Updates the second number.
*****************************
For loop
Variables
If-else condition
Addition operator (+)
Variable updating
Fibonacci sequence logic
