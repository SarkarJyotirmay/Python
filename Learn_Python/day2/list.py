# list = ["Cherry", "Apple", "Banana", "Cherry"]
# print(list[0])

# list[0] = "Dragon fruit"

# print(list)

# fruits = list

# fruits[0] = "Mango"

# print(fruits)
# print(list)

# list.append(100)
# list.insert(2, "Huahuahaha")

# print
# print(list)

# type
# print(type(list))

# loop over 
# for fruit in list :
#     print(fruit, end=" ")
# print()

# length
# print(len(list))

# check element exist
# print("Banana" in list)

# sub list
# print(list[0:3]) # 0 - 2 elements

nums1 = [1,2,3,4,5]
nums2 = [10,20]

# print(nums1.extend(nums2)) # in place so returning nothing

# print(nums1)

# print(len(nums1))

# nums1.insert(10, 10000)

# print(nums1)
# print(len(nums1))

# remove & pop
# nums1.pop()
# nums1.remove(1)
# print(nums1)


# change in a range
# nums1[1:3] = [20, 30]

# print(len(nums1))

# nums1.sort()
# print(nums1)
# nums1.sort(reverse=True)
# print(nums1)

# list comprehension
# my_bucket = ["banana", "apple", "cherry"]

# my_fav = [item for item in my_bucket if "a" in item]

# print(my_fav)
# my_fav[0] = "mango"
# print(my_fav)
# print(my_bucket)

fruits = ["apple", "mango", ["banana", "kiwi", "papaya"]]
print("papaya" in ["banana", "kiwi", "papaya"] in fruits)

