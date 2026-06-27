class Medicine:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_function(key)

        while self.table[index] is not None:
            index = (index + 1) % self.size

        self.table[index] = (key, value)

    def search(self, key):
        index = self.hash_function(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + 1) % self.size

            if index == start_index:
                break

        return None


# Create hash table
ht = HashTable(10)

# Sample data
ht.insert("Panadol", Medicine("Panadol", 5.5, 10))
ht.insert("Aspirin", Medicine("Aspirin", 7.0, 5))
ht.insert("VitaminC", Medicine("VitaminC", 12.0, 20))


# ===== MENU SYSTEM =====
while True:
    print("\n===== Pharmacy System =====")
    print("1. Display medicines")
    print("2. Insert medicine")
    print("3. Search medicine")
    print("4. Exit")
    print("5. Performance comparison")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n--- Medicine List ---")
        for item in ht.table:
            if item is not None:
                med = item[1]
                print(med.name, med.price, med.quantity)

    elif choice == "2":
        name = input("Enter name: ")
        price = float(input("Enter price: "))
        qty = int(input("Enter quantity: "))

        ht.insert(name, Medicine(name, price, qty))
        print("Medicine added!")

    elif choice == "3":
        name = input("Enter name to search: ")
        result = ht.search(name)

        if result:
            print("Found:", result.name, result.price, result.quantity)
        else:
            print("Not found")

    elif choice == "4":
        print("Exiting...")
        break

    elif choice == "5":
        import time

        print("\nRunning performance comparison...")

        array = [
            Medicine("Panadol", 5.5, 10),
            Medicine("Aspirin", 7.0, 5),
            Medicine("VitaminC", 12.0, 20)
        ]

        search_key = "VitaminC"

        # Hash Table Search
        start = time.time()
        ht.search(search_key)
        end = time.time()
        print("Hash Table Search Time:", end - start)

        # Array Search
        start = time.time()
        for med in array:
            if med.name == search_key:
                break
        end = time.time()
        print("Array Search Time:", end - start)

    else:
        print("Invalid choice")

