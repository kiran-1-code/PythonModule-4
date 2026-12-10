d = {'c': 'orange', 'a': 'apple', 'b': 'banana'}

sort_keys = dict(sorted(d.items()))

sort_values = dict(sorted(d.items(), key=lambda item: item[1]))

print("Original dictionary:", d)
print("Sorted by keys:", sort_keys)
print("Sorted by values:", sort_values)