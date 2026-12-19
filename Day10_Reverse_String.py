# Get a string from the user
text = input("Enter a string: ")

# Initialize an empty string
reverse = ""

# Start from the last character
i = len(text) - 1

# Reverse the string using while loop
while i >= 0:
    reverse = reverse + text[i]
    i = i - 1

# Display the reversed string
print("Reversed string:", reverse)



OUTPUT 
=========
 Enter a string: hello
Reversed string: olleh


EXPLANATION 
=============
i = len(text) - 1 starts from the last character.
text[i] gets one character at a time.
reverse = reverse + text[i] adds the character.
i = i - 1 moves to the previous character.
The loop stops when i becomes less than 0.

Concepts learned
=================
While loop
String indexing
len() function
String concatenation



 shortest Method 
********************
text=print("enter a string")
reverse=[::-1]
print ("reversed string ",reverse)


OUTPUT 
==========

Enter a string: hello
Reversed string: olleh
