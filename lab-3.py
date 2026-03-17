def part1():
    print("\n-------------------- PART 1.LISTS --------------------")

    #1.Shopping List
    print("\n1.Shopping List")
    shopping_list = ["apple", "milk", "bread"]
    shopping_list.append("eggs")
    shopping_list.insert(0, "coffee")
    shopping_list.remove("milk")
    print("Final list:", shopping_list)
    print("Length:", len(shopping_list))

    #2.Top Three Scores
    print("\n2.Top Three Scores")
    scores = [45, 88, 92, 70, 55, 99, 81]
    scores.sort(reverse=True)
    top_three = scores[:3]
    print("Top 3 scores:", top_three)

    #3.Even Numbers
    print("\n3.Even Numbers")
    evens = [x for x in range(0, 21) if x % 2 == 0]
    print("Even numbers:", evens)

    #4.Dynamic Guest List
    print("\n4.Dynamic Guest List")
    guests = ["Alice", "Bob", "Charlie", "Diana"]
    name = input("Enter guest name: ")
    if name in guests:
        print("Guest found at index:", guests.index(name))
    else:
        print("Guest not on the list")

    #5.List Statistics
    print("\n5.List Statistics")
    numbers = [12, 4, 56, 17, 8, 99, 1, 43, 25, 30]
    print("Minimum:", min(numbers))
    print("Maximum:", max(numbers))
    print("Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))


def part2():
    print("\n-------------------- PART 2.TUPLES --------------------")

    #1.Immutable Coordinates
    print("\n1.Immutable Coordinates")
    coordinates = (40.7128, -74.0060, 50)
    print("Original tuple:", coordinates)
    print("First element:", coordinates[0])
    print("Second element:", coordinates[1])

    #coordinates[2] = 100
    #This causes an error because tuples have immutability, meaning their elements cannot be changed after creation.

    #2.Singleton Tuple
    print("\n2.Singleton Tuple")
    not_a_tuple = (42)
    is_a_tuple = (42,)
    print("Type of not_a_tuple:", type(not_a_tuple))
    print("Type of is_a_tuple:", type(is_a_tuple))
    #The trailing comma is necessary to create a tuple with one element.

    #3.Tuple Unpacking
    print("\n3.Tuple Unpacking")
    movie = ("Inception", 2010, "Christopher Nolan")
    title, year, director = movie
    print(f"The movie {title} was directed by {director} in {year}.")

    #4.Bypassing Immutability
    print("\n4.Bypassing Immutability")
    colors = ("red", "green", "blue")
    color_list = list(colors)
    color_list.append("yellow")
    colors = tuple(color_list)
    print("Updated tuple:", colors)

    #5.Tuple Search&Count
    print("\n5.Tuple Search&Count")
    nums = (1, 2, 3, 2, 4, 2, 5)
    print("Count of number 2:", nums.count(2))
    print("Index of first 3:", nums.index(3))
    print("Is 10 in tuple?", 10 in nums)


def part3():
    print("\n-------------------- PART 3.DICTIONARY --------------------")

    #1.The Basics
    print("\n1.The Basics")
    student = {"name": "John", "age": 20, "grade": "A"}
    print("Name:", student["name"])
    print("Using get():", student.get("name", 0.0))
    student["age"] = 21
    student["major"] = "Computer Science"
    print("Updated dictionary:", student)

    #2.Safe Removal
    print("\n2.Safe Removal")
    inventory = {"apples": 10, "bananas": 5, "oranges": 8}
    print("Removed bananas:", inventory.pop("bananas"))
    print("Try to remove pears:", inventory.pop("pears", "No key"))
    print("Inventory now:", inventory)

    #3.Iteration&Formatting
    print("\n3.Iteration&Formatting")
    prices = {"laptop": 1200, "mouse": 25, "keyboard": 80}
    for item, price in prices.items():
        print(f"The price of {item} is {price}")

    #4.Sorting
    print("\n4.Sorting")
    capitals = {"Ukraine": "Kyiv", "France": "Paris", "Germany": "Berlin", "Italy": "Rome"}
    for country in sorted(capitals):
        print(country)

    #5.Frequency Counter
    print("\n5.Frequency Counter")
    text = "apple banana apple cherry banana apple"
    words = text.split()
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    print("Word counts:", count)


def part4():
    print("\n-------------------- PART 4.SETS --------------------")

    #1.Basics
    print("\n1.Basics")
    fruits = ["apple", "banana", "orange", "apple", "kiwi", "banana"]
    unique_fruits = set(fruits)
    print("Unique fruits:", unique_fruits)
    print("Number of elements:", len(unique_fruits))
    unique_fruits.add("mango")
    print("After adding mango:", unique_fruits)

    #2.Safe Removal
    print("\n2.Safe Removal")
    numbers = {10, 20, 30, 40, 50}
    numbers.remove(20)
    numbers.discard(100)
    #discard() does not throw an error if the element does not exist.
    print("Set after removals:", numbers)
    print("Random removed element:", numbers.pop())

    #3.Operations
    print("\n3.Union&Intersection")
    group_a = {"Ivan", "Oleg", "Maria", "Anna"}
    group_b = {"Anna", "Dmitry", "Maria", "Elena"}
    print("Union:", group_a | group_b)
    print("Intersection:", group_a & group_b)

    #4.Difference&Uniqueness
    print("\n4.Difference&Uniqueness")
    print("Only in group_a:", group_a - group_b)
    print("Unique to each group:", group_a ^ group_b)

    #5.Subsets&Verification
    print("\n5.Subsets&Verification")
    set_x = {1, 2, 3, 4, 5}
    set_y = {2, 4}
    print("Is set_y a subset of set_x?", set_y.issubset(set_x))
    print("Is set_x a superset of set_y?", set_x.issuperset(set_y))
    set_y.add(10)
    print("After adding 10, is set_y still a subset?", set_y.issubset(set_x))


while True:
    print("\n-------------- MENU --------------")
    print("1-Lists")
    print("2-Tuples")
    print("3-Dictionary")
    print("4-Sets")
    print("0-Exit")

    choice = input("Choose part: ")

    if choice == "1":
        part1()
    elif choice == "2":
        part2()
    elif choice == "3":
        part3()
    elif choice == "4":
        part4()
    elif choice == "0":
        print("Exit...")
        break
    else:
        print("Invalid choice")