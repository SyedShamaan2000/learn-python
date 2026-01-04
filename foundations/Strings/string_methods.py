# upper()	Converts a string into upper case
def convert_to_uppercase(input_string):
    return input_string.upper()

# lower()	Converts a string into lower case
def convert_to_lowercase(input_string):
    return input_string.lower()

# capitalize()	Converts the first character to upper case
def capitalize_first_character(input_string):
    return input_string.capitalize()

# title()	Converts the first character of each word to upper case
def convert_to_title_case(input_string):
    return input_string.title()

# swapcase()	Swaps cases, lower case becomes upper case and vice versa
def swap_case(input_string):
    return input_string.swapcase()

# strip()	Removes any leading (spaces at the beginning) and trailing (spaces at the end) characters (space is the default leading character to remove)
def strip_whitespace(input_string):
    return input_string.strip()

# len()	Returns the length of a string
def get_string_length(input_string):
    return len(input_string)

# count()	Returns the number of occurrences of a substring in the string
def count_substring(input_string, substring):
    return input_string.count(substring)

# find()	Searches the string for a specified value and returns the position of where it was found
def find_substring(input_string, substring):
    return input_string.find(substring)

# replace()	Replaces a specified phrase with another specified phrase
def replace_substring(input_string, old_substring, new_substring):
    return input_string.replace(old_substring, new_substring)

# split()	Splits the string at the specified separator, and returns a list
# The split() method splits the string into substrings if it finds instances of the separator:
a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']
def split_string(input_string, separator=None):
    return input_string.split(separator)

# join()	Joins the elements of an iterable to the end of the string
def join_strings(separator, iterable):
    return separator.join(iterable)
# Example usage:
# my_list = ['Hello', 'World']
# result = join_strings(" ", my_list)  # returns 'Hello World'