basket1 = {"apple", "banana", "mango", "apple", "grape"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1: ", basket1)
print("Basket 2: ", basket2)
basket1.add("orange")
print("Basket 1 after adding orange: ", basket1)
common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets: ", common_fruits)


import array as arr
fruits_count = arr.array('i', [3, 5, 2, 4])
print("Fruit counts after adding items: ", fruits_count)
countOf4 = fruits_count.count(4)
print("Number of times 4 appears: ", countOf4)
fruits_count.reverse()
print("Reversed fruit counts array: ", fruits_count)

print("====================CLASS FRUIT BASKET ORGANIZER====================")
print("Basket 1: ", basket1)
print("Basket 2: ", basket2)
print("Shared fruits: ", common_fruits)
print("Fruits count: ", fruits_count)
print("====================================================================")