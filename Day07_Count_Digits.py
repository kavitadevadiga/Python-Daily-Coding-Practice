# Get a number from the user
num = int(input("Enter a number: "))

# Initialize count to 0
count = 0

# Count the digits
while num > 0:
    count = count + 1
    num = num // 10

# Display the result
print("Number of digits:", count)


OUTPUT 
=========
Enter a number: 12345
Number of digits: 5


Explanation 
**************
count = 0 starts the count at zero.
while num > 0 repeats until the number becomes zero.
count = count + 1 increases the count by one.
num // 10 removes the last digit.
  
Concepts learned
***************
While loop
Floor division (//)
Counter variable
Integer operations
