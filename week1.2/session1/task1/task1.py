# Week 1.2, Session 1: Task 1

# Create a shopping list
shopping = ["egg","milk","flour","carrots"]
print(shopping)

# We forgot something so add it to list
shopping.append("bananas")
print(shopping)

# We bought something so remove it from the list
shopping.remove("eggs")
print(shopping)

# Replace banana with grapes
index_bananas = shopping.index("bananas")
print(index_bananas)
shopping[index_bananas] = "grapes"
print(shopping)

# Add yoghurt, just after milk
index_milk = shopping.index("milk")
print(index_milk)
shopping.insert(index_milk+1, "yoghurt")
print(shopping)
