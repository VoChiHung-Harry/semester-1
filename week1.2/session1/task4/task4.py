# Week 1.2, Session 1: Task 4

fruit = {"apple", "orange", "tomato"}
vegetables = {"leek", "tomato", "potato"}

# What do you think will be printed here?
# Answer: {"tomamto"}.intersection() returns only the items that appear in
# Both sets, and "tomato" is the only item that fruit and vegetables share
both = fruit.intersection(vegetables)
print(both)

# Why does the following code diplay five items?
# Answer: union() combines all items from both sets. The sets have 3+3=6
# Items in total, but "tomato" is in both sets and a set cannot contain duplicates, so it is only counted once, giving 5 items
food = fruit.union(vegetables)
print(food)

# Add an item to fruit
add_item = fruit.add("banana")
print(fruit)

# Remove an item from vegetables
remove_item = vegetables.discard("leek")
print(vegetables)

# Find and display symmetric difference of the two sets
# (Items that are in one set or the other, but not in both)
dif = fruit.symmetric_difference(vegetables)
print(dif)