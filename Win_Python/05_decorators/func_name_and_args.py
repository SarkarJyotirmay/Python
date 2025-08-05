def decorator(fn):
    def wrapper(*args, **kwargs):
        args_val = ", ".join(str(arg) for arg in args)
        kwargs_val = ", ".join(f"{k} = {v}" for k,v in kwargs.items())
        
        print("args =>",args_val)
        print("kwargs =>",kwargs_val)
        print(f"Function name is {fn.__name__}")
        return fn(*args, **kwargs)
        
    return wrapper

@decorator
def greet(name, greet="Hello"):
    print(f"{greet}, {name}")

@decorator
def kaise_ho(name, **kwargs):
    print(f"{", ".join(kwargs.values())} to-> {name}")
    
# greet("Jyotirmay", greet="Namaste" )
kaise_ho("Jyotirmay", eng="Hello", hindi="namaste", beng="nomoskar dada", kannada="wannakam")