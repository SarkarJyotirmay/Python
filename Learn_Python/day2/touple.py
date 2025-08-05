colors = ("red", "blue", "yellow", "green")
fruits = ("apple",) # for a single item touple coma is mandatory

# print(colors)
# print(type(colors))
# print(fruits)
# print(type(fruits))

# length
# print(len(colors))

# print(colors[1:3])

# Indexing is same

# reverse a touple
nums = (1,2,3,4,5)

ans = [];
for i in reversed(nums) :
    ans.append(i)
ans = tuple(ans)
print(ans)
print(type(ans))