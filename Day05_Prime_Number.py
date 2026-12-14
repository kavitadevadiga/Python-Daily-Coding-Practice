# Program to check prime number

# Get a number from the user
num = int(input("Enter a number: "))

# Check if the number is greater than 1
if num > 1:

    # Check numbers from 2 to num-1
    for i in range(2, num):

        # Check if divisible
        if num % i == 0:
            print("Not a prime number")
            break

    else:
        print("Prime number")

else:
    print("Not a prime number")



OUTPUT 
================
Enter a number: 7
Prime number

Enter a number: 10
Not a prime number

Concepts Learned
********************
For loop
If-else condition
Modulus (%) operator
Break statement
Range function
