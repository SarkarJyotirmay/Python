# colors = {"red", "yellow", "green", "red"}

# print(colors) # one red will be ignored

# colors.add("pink")
# colors.add("purple")

# more_colors = ["crimson red", "cherry pink", "rose-500"]
# colors.update(more_colors)

# print(len(colors))
# print(colors)
# print(type(set))

# # access
# for x in colors :
#     print(x, end=" ")
# print()

# print("red" in colors)

# colors.remove("cherry pink")
# colors.discard("red-500") # will not throw error even red-500 not present in set
# print(colors)

s1 = {"a", "b", "c"}
s2 = {"a", "d", "e"}

# s3 = s1.union(s2) # will return new set
# print(s1, s2, s3)

# s1.update(s2) 
# print(s1)

# keep only those are duplicate duplicates while joining
# s1.intersection_update(s2)
# print(s1)

# Keep those only who are not duplicate
# s1.symmetric_difference_update(s2)
# print(s1)

# given 3 arrays find common elements in 3 arrays usig sets
a1 = [1,5,10,20,40,80]
a2 = [6,7,20,80,100]
a3 = [3,4,15,20,30,70,80,120]

# o/p -> [20, 80]

s1 = set(a1)
s2 = set(a2)
s3  = set(a3)

s1.intersection_update(s2)
s1.intersection_update(s3)
print(s1)


