# name1 = "Jyotirmay Sarkar"
# description = '''Jyotirmay is a mid 20 boy, with great ambitions.
# He often play cricket with freids as a hobby.'''

# print(description)

# print(len(name1))

# print("o" in name1)

# print(name1.find("o"))

# print(name1.find("Jyo"))

# # slicing
# print(name1[0:3])

# print(name1[0:]) # 0  to end
# print(name1[:3]) # start to 2

# # upper lower capitalize
# print(name1.upper())
# print(name1.lower())
# print(name1.capitalize())


# # to remove tailing spaces
# str = "       hello world"
# print(str.strip())

# # replace
# s1 = "hello world, what a beautiful world it is"
# print(s1.replace("world", "earth", 1))


# fruit1 = "Mango"
# fruit2 = "Apple"
# str = "I have fruits - {f1} and {f2}".format(f1 = fruit1, f2=fruit2)
# print(str)

# find palindrome
str = input("Enter a string ")

def is_palindrome (s) :
    print(s)
    clean_str = s.replace(" ", "").lower()
    print("Clean str",clean_str)
    reversed = clean_str[::-1]
    print("reversed", reversed)
    return clean_str == reversed

print(is_palindrome(str))