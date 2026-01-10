# Data Types

## DataTypes - Classify which type of a value a variable can hold

```python
# Common Data Types
Integer(int) - examples: 10, -5, 0, 1000
Floating(float) - examples: 3.14, -0.5, 1.23e - 5, 2.0
String(str) - "Syed", "Python", "learn"
Booleans(bool) - two values - True or False
List(list) - ordered, changeable, allows duplicate values - ["apple", "banana", "cherry"]
Tuple(tuple) - ordered, unchangeable, allows duplicate values - ("apple", "banana", "cherry")
Set(set) - unordered, unchangeable*, no duplicate values - {"apple", "banana", "cherry"}
Dictionary(dict) - unordered, changeable, no duplicate values - {"name": "Syed", "age": 25}
``` 

### Related Topics
- [Lists](./../Lists/lists.md)
- [Tuple](./../Tuple/tuple.md)
- [Set](./../Set/set.md)
- [Dictionary](./../Dictionary/dictionary.md)

### How to check Type of a variable - type()

```python
# Example
a = "Syed"
print(type(a)) # <class 'str'>
```

## 🐍 Python Strings & The Backslash Mystery (\)
If you’ve ever written print("Hello\nWorld") in Python and saw the output split into two lines, you’ve already met the escape character: " \ ". \
The backslash tells Python: “the next character has special meaning.” \
Some common examples: \
\n → new line \
\t → tab \
\ " → escape quotes inside strings \
But what if you want a literal backslash in your string?
 👉 Use raw strings:
```python
print(r"C:\Users\Name")
```
This prints exactly C:\Users\Name without Python interpreting \U as something else.