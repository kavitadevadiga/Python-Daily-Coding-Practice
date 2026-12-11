num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)




output: Enter a number:12345
Reversed number:54321



Concepts learned:

1.while loop
2.Modulus (%) operator
3.Floor division (//) operator
4.Variables
