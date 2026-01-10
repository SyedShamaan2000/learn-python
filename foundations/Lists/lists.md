# List

Lists are used to store multiple items in a single variable.

Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are [Tuple](./../Tuple/tuple.md), [Set](./../Set/set.md), and [Dictionary](./../Dictionary/dictionary.md), all with different qualities and usage.

Lists are created using square brackets:
```python
my_list = ["apple", "banana", "cherry"]
```

Lists can contain items of different data types:
```python
mixed_list = [1, "hello", 3.14, True, [1, 2, 3], {"key": "value"}]
print(mixed_list)  # Output: [1, 'hello', 3.14, True, [1, 2, 3], {'key': 'value'}]
```

Lists are ordered, changeable, and allow duplicate values. Each item in a list has an index, starting from 0.

You can access list items by referring to their index:
```python
print(my_list[0])  # Output: apple
```

You can get the index of an item using the `index()` method:
```python
print(my_list.index("banana"))  # Output: 1
```

You can change list items by referring to their index:
```python
my_list[1] = "blueberry"
print(my_list)  # Output: ['apple', 'blueberry', 'cherry']
```

You can add items to a list using the `append()` method:
```python
my_list.append("date")
print(my_list)  # Output: ['apple', 'blueberry', 'cherry', 'date']
```

You can remove items from a list using the `remove()` method:
```python
my_list.remove("cherry")
print(my_list)  # Output: ['apple', 'blueberry', 'date']
```

You can loop through the list items using a `for` loop:
```python
for item in my_list:
    print(item)
```

You can find the length of a list using the `len()` function:
```python
print(len(my_list))  # Output: 3
```

You can also use negative indexing to access items from the end of the list:
```python
print(my_list[-1])  # Output: date
```

You can slice lists to get a subset of items:
```python
print(my_list[0:2])  # Output: ['apple', 'blueberry']
```

You can get the count of a specific item in a list using the `count()` method:
```python
my_list.append("apple")
print(my_list.count("apple"))  # Output: 2
```

You can sort a list using the `sort()` method:
```python
my_list.sort()
print(my_list)  # Output: ['apple', 'apple', 'blueberry', 'date']
```

You can reverse a list using the `reverse()` method:
```python
my_list.reverse()
print(my_list)  # Output: ['date', 'blueberry', 'apple', 'apple']
```

You can copy a list using the `copy()` method:
```python
new_list = my_list.copy()
print(new_list)  # Output: ['date', 'blueberry', 'apple', 'apple']
```

You can clear all items from a list using the `clear()` method:
```python
my_list.clear()
print(my_list)  # Output: []
```

You can create a list using the `list()` constructor:
```python
new_list = list(("kiwi", "mango", "papaya"))
print(new_list)  # Output: ['kiwi', 'mango', 'papaya']
``` 

You can get the contains of a list using the `in` keyword:
```python
print("mango" in new_list)  # Output: True
```

You can sum up numeric items in a list using the `sum()` function:
```python
num_list = [1, 2, 3, 4, 5]
print(sum(num_list))  # Output: 15
```

You can find the maximum and minimum values in a list using the `max()` and `min()` functions:
```python
print(max(num_list))  # Output: 5
print(min(num_list))  # Output: 1
```

You can concatenate two lists using the `+` operator:
```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined_list = list1 + list2
print(combined_list)  # Output: [1, 2, 3, 4, 5, 6]
```

You can repeat a list using the `*` operator:
```python
repeated_list = list1 * 2
print(repeated_list)  # Output: [1, 2, 3, 1, 2, 3]
```

You can unpack a list into variables:
```python
a, b, c = list1
print(a)  # Output: 1
print(b)  # Output: 2
print(c)  # Output: 3
```

You can convert a string to a list using the `split()` method:
```python
text = "hello world"
text_list = text.split()
print(text_list)  # Output: ['hello', 'world']
```

You can join a list into a string using the `join()` method:
```python
joined_text = " ".join(text_list)
print(joined_text)  # Output: hello world
```

You can iterate over a list with both index and value using the `enumerate()` function:
```python
for index, value in enumerate(new_list):
    print(index, value)
# Output:
# 0 kiwi
# 1 mango
# 2 papaya
```

You can sort a list in reverse order by passing the `reverse=True` argument to the `sort()` method:
```python
new_list.sort(reverse=True)
print(new_list)  # Output: ['papaya', 'mango', 'kiwi']
```

You can insert an item at a specific index using the `insert()` method:
```python
new_list.insert(1, "banana")
print(new_list)  # Output: ['papaya', 'banana', 'mango', 'kiwi']
```

You can extend a list by appending elements from another list using the `extend()` method:
```python
new_list.extend(["orange", "grape"])
print(new_list)  # Output: ['papaya', 'banana', 'mango', 'kiwi', 'orange', 'grape']
```

You can remove an item at a specific index using the `pop()` method:
```python
removed_item = new_list.pop(2)
print(removed_item)  # Output: mango
print(new_list)  # Output: ['papaya', 'banana', 'kiwi', 'orange', 'grape']
```

You can find the index of an item starting from a specific index using the `index()` method with two arguments:
```python
print(new_list.index("kiwi", 1))  # Output: 2
```

You can create a list comprehension to generate a new list based on existing lists:
```python
squared_numbers = [x**2 for x in range(6)]
print(squared_numbers)  # Output: [0, 1, 4, 9, 16, 25]
```

You can filter a list using a list comprehension with a condition:
```python
even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)  # Output: [0, 2, 4, 6, 8]
```

