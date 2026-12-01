
s = "racecar"

# left = 0
# right = len(s) - 1
# is_palindrome = True

# while left < right:
#     if s[left] != s[right]:
#         is_palindrome = False
#         break
#     left += 1
#     right -= 1
# print(is_palindrome)


def palindrome_str(s,left,right):
    if left>=right:
        return True
    if s[left]!=s[right]:
        return False
    return palindrome_str(s,left+1,right-1)


s = "racecar"
print(palindrome_str(s,0,len(s)-1))

    
