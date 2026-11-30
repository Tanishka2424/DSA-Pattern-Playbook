s = input("Enter a string: ")
rev = ""

for i in range(len(s) -1, -1, -1):
    rev = rev + s[i]

if rev == s:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")