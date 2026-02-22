""" shopping_list = ["apples", "bred", "milk"]
print(f"we have {len(shopping_list)} item on the list.")
shopping_list.extend(["flour", "sugar"])
print(f"we have {len(shopping_list)} item on the list.")
print(shopping_list)
for item in shopping_list:
    print(item) """


""" shopping_list = ["apples", "bred", "milk"]
print(f"we have {len(shopping_list)} item on the list.")
n = shopping_list.count("cheese")
print(f"There are {n} cheese items on the list.")
print(f"we have {len(shopping_list)} item on the list.")
print(shopping_list) """


""" shopping_list = ["apples", "bred", "milk"]
print(shopping_list[1])
apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas" """


""" shopping_list = ["apples", "bred", "milk"]
found = False
for item in shopping_list:
    if item =="milk":
        found = True
        break
    if found:
        print("milk is already on the list.")
    else:
        print("There is no milk on the list.") """


""" shopping_list = ["apples", "bred", "milk"]
print(shopping_list)
shopping_list.reverse()
print(shopping_list) """


shopping_list = ["apples", "bred", "milk"]
random_item = random.choice(shopping_list)
print(random_item)

