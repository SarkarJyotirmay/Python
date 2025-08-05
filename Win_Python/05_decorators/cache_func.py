import time

def cache(fn):
    cache_store = {}
    def wrapper(*args):
        print(cache_store)
        print(args)
        if args in cache_store:
            return cache_store[args]
        
        res = fn(*args)
        
        cache_store[args] = res
        return res
        
    return wrapper

@cache
def sum(a,b):
    print("fetching something")
    time.sleep(4)
    return a+b

print(sum(2,3))
print(sum(2,3))
print(sum(3,4))
print(sum(3,4))
print(sum(2,3))

