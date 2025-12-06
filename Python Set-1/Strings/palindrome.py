# s = "madam"
# if s == s[::-1]:
#     print("Palindrome")
# else:
#     print("Not palindrome")

#USING RECURSION

def palindrome(s):
    if len(s) <= 1:  
        return True
    if s[0] == s[-1]:
        return palindrome(s[1:-1]) 
    else:
        return False


word = input("Enter a string: ")

if palindrome(word):  
    print("Palindrome")
else:
    print("Not Palindrome")
