# Create an array
a = [10, 25, 5, 40, 15]

# Assume first element is smallest
min = a[0]

# Check each element
for i in range(1, len(a)):
    if a[i] < min:
        min = a[i]

# Display the smallest element
print("Smallest element:", min)



OUTPUT 
===========
Smallest element: 5




Simple explanation
=====================
Array: [10, 25, 5, 40, 15]
First, assume 10 is the smallest.
Compare 25 with 10. No change.
Compare 5 with 10. Now 5 is smallest.
Compare 40 with 5. No change.
Compare 15 with 5. No change.
Finally, 5 is the smallest element.
  
Concepts learned
==================
List (array)
For loop
If condition
Comparison operator (<)
