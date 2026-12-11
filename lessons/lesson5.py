# @abstractmethod
# @staticmethod
# @classmethod
# @property




# say_hello = hello
#
# say_hello()

def simple_def(func):
    print("до выполнения ")
    func()
    print("после выполнения ")

# simple_def(hello)

def outer():
    def inner():
        print("Я внутренняя функция!!")
    return inner

resul = outer()
# resul()

def my_decorator(func):
    def wrapper():
        print("до выполнения ")
        func()
        print("после выполнения ")
    return wrapper
@my_decorator
def hello(name):
    print("Hello")
@my_decorator
def hello_2():
    print("Hello")
@my_decorator
def hello_3():
    print("Hello")

# test_dec = my_decorator(hello)
# test_dec_2 = my_decorator(hello_2)
# test_dec_3 = my_decorator(hello_3)

# test_dec()
# test_dec_2()
# test_dec_3()



def greeting_decorator(func):
    def wrapper(value):
        print(f"Hello {value}")
        func(value)
    return wrapper

@greeting_decorator
def greeting(name):
    print(f"How are you {name}?")

# greeting("ardager")


def repeat_decorator(value):
    def decorator(sms):
        def wrapper(name):
            for i in range(value):
                sms.role == admin
                sms.command

        return wrapper
    return decorator

@repeat_decorator(4)
def say_hello(name):
    print(f"Hello {name}")

# say_hello("Ardager")

def class_decorator(cls):
    class NewClass(cls):
        def new_method(self):
            print("New method!!")
    return NewClass

@class_decorator
class OldClass:
    def old_method(self):
        print("Old method!!")

testh_obj = OldClass()

# print(type(test_obj))
# test_obj.old_method()
# test_obj.new_method()

# @send_msg(sms):


# @is_admin
# @sommand