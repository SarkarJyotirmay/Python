input_str = input("Enter a string ")

print("Taken", input_str)

def is_palindrome (s) :
    print(s)

    clean_str = s.replace(" ", "").lower()
    print("Clean str",clean_str)

    reversed = clean_str[::-1]
    print("reversed", reversed)

    return clean_str == reversed

print(is_palindrome(input_str))