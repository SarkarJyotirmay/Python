# phones = {
#     "jyo": 12345,
#     "deep": 23456,
#     "john": 34567
# }

# print(phones)

# print(type(phones))

# print(phones["john"])
# print(phones.get("john"))

# for phone in phones:
#     print(phones[phone])

# print(phones.keys())
# print(phones.values())


# phones["kiya"] = 89898
# phones["kiya"] = 45678

# more_phones = {
#     "joy": 67878
# }

# phones.update(more_phones)

# print(phones)

# phones.pop("joy")

# phones.popitem() # removes last item

# # phones.clear() # empty the dictionry


# print(phones)

# for key,val in phones.items():
#     print(key, "->", val)

# areas = {
#     "area1": {
#         "a": 1,
#         "b": 2,
#         "c": 3
#     },
#     "area2": {
#         "x": 7,
#         "y": 8,
#         "z": 9
#     }
# }

# print(areas["area1"]["a"])


# nums = {
#     "a": 1,
#     "b": 2,
#     "c": 3
# }

# # print sum
# print(sum(nums.values()))

# solve paradox
input_str = input("Enter a string")
n = int(input("Enter a number (n)"))

alphabets = "abcdefghijklmnopqrstuvwxyz"
reverse = alphabets[::-1]

dict1 = dict(zip(alphabets, reverse))

# print(dict1)

prefix = input_str[0:n-1]
suffix = input_str[n-1:]

# print("prefix ->", prefix)
# print("suffix ->", suffix)

mirror = ""

for i in range(0, len(suffix)):
    mirror = mirror + dict1[suffix[i]]

res = prefix + mirror

print(res)