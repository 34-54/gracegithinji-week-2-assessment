#setup
colors = ["red",  "green", "yellow"]
fruits = ["apple", "banana", "pear"]
total_combinations = 0
print("Color-Fruit combinations:")
#colors
for color in colors:
#fruits
    for fruit in fruits:
#combination
      print(f"{color}:{fruit}")
    total_combinations = total_combinations + 1
#final
print(f"Total combinations:{total_combinations}")                