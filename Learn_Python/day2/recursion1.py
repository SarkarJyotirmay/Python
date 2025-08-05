# find factorial
# def factorial (n) :
#     if(n <= 1) :
#         return 1
#     ans =  n * factorial(n-1)
#     return ans

# print(factorial(0))

# print in reverse from n to 1
# def printReverse (n):
#     if(n == 0):
#         return
#     print(n)
#     printReverse(n-1)

# printReverse(5)

# def printForrward (n):
#     if n == 0:
#         return
#     printForrward(n-1)
#     print(n)

# find sum
# def findSum (n):
#     if(n == 0):
#         return 0
#     return n + findSum(n-1)

# print(findSum(5))

# find a to the power b
def findPow (a, b) :
    if(b == 1) :
        return a 
    return a * findPow(a, b-1)

print(findPow(5,3))