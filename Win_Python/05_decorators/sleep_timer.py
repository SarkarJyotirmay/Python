import time

def sleep_timer(fn):
    def wrapper(*args, **kwargs):
        start = time.time()
        print("Wrapper is running", args)
        fn(*args, **kwargs)
        end = time.time()
        print(f"{fn.__name__} ran in {end - start} seconds")
    return wrapper

@sleep_timer
def halter(t):
    time.sleep(t)

# calling

halter(2)

# Explaination