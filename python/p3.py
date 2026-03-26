def log_function_call(func):
    def wrap():
        print("====================")
        print(">>>>>>",end="")
        func()
        print("<<<<<<<")
        print("====================\n")
    return wrap

@log_function_call
def name():
    print("yashu",end="")

@log_function_call
def name2():
    print("ram")

name()
name2()