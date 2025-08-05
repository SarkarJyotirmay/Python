# n = 1 -> * * * * *
'''
n = 2 ->
* * * * *
* * * * *
'''

# n = int(input("Enter a number"))

# for i in range(0,n) :
#     print("* * * * *")

# for i in range(0,n) :
#     str = ""
#     for j in range(0,5) :
#         str += "* "
#     print(str)

'''
n = 4 ->
1 2 3 4 
1 2 3 4 
1 2 3 4 
1 2 3 4 
'''

# n = int(input("Enter a number"))

# for i in range(0, n) :
#     for j in range(1, n+1) :
#         print(j, end=" ")
#     print()

'''
n = 4 ->
1 | A
1 2 | A B
1 2 3 | A B C
1 2 3 4 | A B C D
'''
# n = int(input("Enter a number "))
# for i in range(1, n+1) :
#     for j in range(1, i+1) :
#         ans = chr(64+j)
#         print(ans, end=" ")
#     print()

'''
n = 4 ->
_ _ _ 1 
_ _ 1 2 3 
_ 1 2 3 4 5
1 2 3 4 5 6 7
'''
n = int(input("Entre a number "))
for i in range(1, n+1) :
    # spaces
    for j in range(i, n) :
        print("_", end=" ")
    # numbers
    for k in range(1, 2*i) :
        print(k, end=" ")
    # empty line
    print()
        



