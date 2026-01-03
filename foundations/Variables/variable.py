# Variables in Python
x = 10  # Integer variable
y = 3.14  # Float variable
name = "Alice"  # String variable
is_active = True  # Boolean variable

# Global variable
global_var = "I am global"
def my_function():
    # Local variable
    local_var = "I am local"
    print(local_var)
    print(global_var)

my_function()
print(global_var)
# print(local_var)  # This would raise an error since local_var is not defined globally 