def string_length(s):
    if s == "":
        return 0
    else:
        return 1 + string_length(s[1:])


text = input("Enter a string: ")

result = string_length(text)

print("Length of string =", result)