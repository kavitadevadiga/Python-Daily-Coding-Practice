# Get a string from the user
text = input("Enter a string: ")

# Reverse the string
reverse = ""

i = len(text) - 1

while i >= 0:
    reverse = reverse + text[i]
    i = i - 1

# Check palindrome
if text == reverse:
    print("Palindrome String")
else:
    print("Not a Palindrome String")


OUTPUT 1
========
Enter a string: madam
Palindrome String

OUTPUT 2
===========
Enter a string: hello
Not a Palindrome String

Simple explanation
==================
A palindrome string reads the same forward and backward.
Example: madam
Original: madam
Reverse: madam
Both are equal, so it is a palindrome.
  
Concepts learned
==============  
While loop
String
If-else
String indexing
