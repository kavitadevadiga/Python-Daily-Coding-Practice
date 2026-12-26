# Create a sorted array
a = [10, 20, 30, 40, 50]

# Get the number to search
num = int(input("Enter a number to search: "))

low = 0
high = len(a) - 1

# Perform binary search
while low <= high:
    mid = (low + high) // 2

    if a[mid] == num:
        print("Element found")
        break
    elif a[mid] < num:
        low = mid + 1
    else:
        high = mid - 1

else:
    print("Element not found")

OUTPUT 
========
Enter a number to search: 30
Element found

OUTPUT 
=========
Enter a number to search: 60
Element not found



Simple explanation 
=====================
Binary search finds an element by repeatedly dividing a sorted array into two halves.
Example: [10, 20, 30, 40, 50]
Suppose we search for 40.
Middle element is 30.
40 is greater than 30, so search the right half.
Middle element of the remaining part is 40.
Element found!
  
Concepts learned
================
Binary search
While loop
If-elif-else
low, high, and mid
Integer division (//)


