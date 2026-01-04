# Strings

Strings in python are surrounded by either single quotation marks, or double quotation marks.

`'hello' is the same as "hello".`

### Quotes Inside Quotes
You can use quotes inside a string, as long as they don't match the quotes surrounding the string:
```python
print("It's alright")
print("He is called 'Batman'")
print('He is called "Batman"')
```

### Multiline Strings
You can assign a multiline string to a variable by using three quotes:
```python
a = """Hello World,
Hi All,
Ready to learn python!
let's get started."""
```

### Strings are Arrays???
- Like many other popular programming languages, strings in Python are arrays of unicode characters.
- However, Python does not have a character data type, a single character is simply a string with a length of 1.
- Square brackets can be used to access elements of the string.
```python
a = "Hello, World!"
print(a[1])
```

### Looping Through a String
Since strings are arrays, we can loop through the characters in a string, with a for loop.
```python
for x in "banana":
    print(x)
```

### String Length
To get the length of a string, use the `len()` function.
```python
a = "Hello, World!"
print(len(a))
```

### Check String
To check if a certain phrase or character is present in a string, we can use the keyword `in`.
```python
# Check if "free" is present in the following text:
txt = "The best things in life are free!"
if "free" in txt:
    print("Yes, 'free' is present.")
```

### Check if NOT
To check if a certain phrase or character is NOT present in a string, we can use the keyword `not in`.
```python
# print only if "expensive" is NOT present:
txt = "The best things in life are free!"
if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")
```

### String Concatenation
To concatenate, or combine, two strings you can use the + operator.
```python
a = "Hello"
b = "World"
c = a + " " + b
print(c) # Hello World
```

```python
a = "hi"
print(a*2) # hihi
```

### Slicing
You can return a range of characters by using the slice syntax.
Specify the start index and the end index, separated by a colon, to return a part of the string.
```python
# Get the characters from position 2 to position 5 (not included):
b = "Hello, World!"
print(b[2:5])
```

Slice From the Start
By leaving out the start index, the range will start at the first character:
```python
# Get the characters from the start to position 5 (not included):
b = "Hello, World!"
print(b[:5])
```

Slice To the End
By leaving out the end index, the range will go to the end:

```python
# Get the characters from position 2, and all the way to the end:
b = "Hello, World!"
print(b[2:])
```

### Negative Indexing
Use negative indexes to start the slice from the end of the string:
Get the characters:
From: "o" in "World!" (position -5)
To, but not included: "d" in "World!" (position -2):
```python
b = "Hello, World!"
print(b[-5:-2])
```

Get the last character
```python
b = "Hello"
print(b[-1])
```

## Escape Characters
To insert characters that are illegal in a string, use an escape character. An escape character is a backslash `\` followed by the character you want to insert.
```python
txt = "We are the so-called \"Vikings\" from the north."
print(txt)
```
The escape character allows you to use characters like:
- `\'` Single Quote
- `\"` Double Quote
- `\\` Backslash
- `\n` New Line
- `\r` Carriage Return
- `\t` Tab
- `\b` Backspace
- `\f` Form Feed
- `\ooo` Octal value
- `\xhh` Hex value

## Formatted Strings
Python has several ways to format strings. The most recent method is to use f-strings, introduced in Python 3.6.
```python
name = "John"
age = 30
print(f"My name is {name}. I am {age} years old.")
```
This method is more readable and concise compared to older methods like `str.format()` or the `%` operator.
```python
# Using str.format()
name = "John"
age = 30
print("My name is {}. I am {} years old.".format(name, age))
# Using % operator
name = "John"
age = 30
print("My name is %s. I am %d years old." % (name, age))
```
