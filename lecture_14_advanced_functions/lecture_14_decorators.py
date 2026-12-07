import time

def out_decorator(some_fun):
    def wrapper(args):
        print(type(some_fun))
        print(type(args))
        print(args)

        if args == "Java":
            return "Python!!! Not Java"
        else:
            print("Before...")
            res = some_fun(args)
            print("After...")
            return res

    return wrapper


@out_decorator
def my_fun(name):
    print("Hello", name)


my_fun("Python")


def timer_decorator(fun):
    def wrapper(*args, **kwargs):
        start = time.time()
        print(start)
        fun(*args, **kwargs)
        end = time.time()
        print(end)
        print(f"Finished in {end - start:.5f} seconds")

    return wrapper


@timer_decorator
@out_decorator
def huge_calculations(n):
    for i in range(n):
        for j in range(n):
            print(i, j)


huge_calculations(100)
