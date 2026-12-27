# def check(a):

#     try:
#         if  not a.isdigit():
#             raise Exception("Not a number")
#     except Exception as e:
#         return e
#     return int(a)


# print(check("a12"))
# print(check("123"))


def funcdec(func):
    def wrapper(*args,**kwargs):
        print('Before')
        print('calling the func',func(*args,**kwargs))
        print('After')
    return wrapper

@funcdec
def check(a,b):
    return a+b


check(12,2)