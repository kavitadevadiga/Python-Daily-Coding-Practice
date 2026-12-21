# Create an array
a = [10, 25, 5, 40, 15]

# Assume first element is largest
max = a[0]

# Check each element
for i in range(1, len(a)):
    if a[i] > max:
        max = a[i]

# Display the largest element
print("Largest element:", max)

OUTPUT 
========
Largest element: 40


Simple explanation
====================
Array: [10, 25, 5, 40, 15]
First, assume 10 is the largest.
Compare 25 with 10. Now 25 is largest.
Compare 5 with 25. No change.
Compare 40 with 25. Now 40 is largest.
Compare 15 with 40. No change.
Finally, 40 is the largest element.
  
tip:
*****
Why not start from 0?
Because we already stored the first element (10) in max. There is no need to compare it with itself again.
Remember:
range(0, len(a)) → starts from the first element.
range(1, len(a)) → starts from the second element.
Both can work, but range(1, len(a)) avoids an unnecessary comparison.
  
Concepts learned
=================
Array (list)
For loop
If condition
Comparison operator (>)
