# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program
```
d = {'c': 'orange', 'a': 'apple', 'b': 'banana'}

sort_keys = dict(sorted(d.items()))

sort_values = dict(sorted(d.items(), key=lambda item: item[1]))

print("Original dictionary:", d)
print("Sorted by keys:", sort_keys)
print("Sorted by values:", sort_values)
```

## Sample Output
<img width="500" height="500" alt="pym4q3" src="https://github.com/user-attachments/assets/fba12849-34b2-41e0-afef-2f1149a54cc6" />

## Result

