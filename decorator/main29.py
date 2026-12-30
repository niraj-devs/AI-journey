from functools import wraps


def my_decorator(func):

    @wraps(func)
    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper


@my_decorator
def greet():
    """This function greets the user."""
    print("Hello bro!")


print(greet.__name__)
print(greet.__doc__)