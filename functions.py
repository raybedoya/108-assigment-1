#function is block of code that only runs when it is called

#simple function example
def my_function():
    print("This is my function")

my_function()

def my_function():
    print("this is another function")

def print_full_name(fname, flast_name):
    print(f"The name is: {fname} {flast_name}") #the name is ******

print_full_name("Ray","Bedoya")

#a different way to do the same thing as above
def get_full_name_two(fname, flast_name):
    return f"{fname} {flast_name}"

full_name = get_full_name_two("Ray","Bedoya")
print(full_name)

#subtraction/math function construct.
def print_subtract(x,y):
    return x-y

result= print_subtract(10,3)
print(result)

