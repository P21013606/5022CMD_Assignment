class Transaction:
    def __init__(self, transactionID, customerName, productName, amount, transactionDate):
        self.transactionID = transactionID
        self.customerName = customerName
        self.productName = productName
        self.amount = amount
        self.transactionDate = transactionDate

    def display(self):
        print(self.transactionID, self.customerName,
              self.productName, self.amount,
              self.transactionDate)


# Sample Transaction Records
transactions = [
    Transaction(1005, "Ali", "Laptop", 3500, "2025-07-01"),
    Transaction(1002, "John", "Mouse", 80, "2025-07-02"),
    Transaction(1008, "Sara", "Keyboard", 150, "2025-07-03"),
    Transaction(1001, "David", "Monitor", 900, "2025-07-04"),
    Transaction(1004, "Aina", "Printer", 600, "2025-07-05"),
    Transaction(1007, "Jack", "SSD", 450, "2025-07-06"),
    Transaction(1003, "Maria", "RAM", 300, "2025-07-07"),
    Transaction(1009, "Tom", "Speaker", 200, "2025-07-08"),
    Transaction(1006, "Emma", "Webcam", 120, "2025-07-09"),
    Transaction(1010, "Chris", "Tablet", 1800, "2025-07-10")
]


# Merge Sort
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2

        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i].transactionID < right[j].transactionID:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


# Binary Search
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid].transactionID == target:
            return arr[mid]

        elif arr[mid].transactionID < target:
            low = mid + 1

        else:
            high = mid - 1

    return None


# Linear Search
def linear_search(arr, target):
    for transaction in arr:
        if transaction.transactionID == target:
            return transaction

    return None


# Menu System
while True:
    print("\n===== Transaction Management System =====")
    print("1. Display all transactions")
    print("2. Sort transactions using Merge Sort")
    print("3. Search transaction using Binary Search")
    print("4. Search transaction using Linear Search")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n--- Transaction Records ---")
        for transaction in transactions:
            transaction.display()

    elif choice == "2":
        merge_sort(transactions)

        print("\nTransactions Sorted Successfully")
        for transaction in transactions:
            transaction.display()

    elif choice == "3":
        transaction_id = int(input("Enter Transaction ID: "))

        result = binary_search(transactions, transaction_id)

        if result:
            print("\nTransaction Found:")
            result.display()
        else:
            print("Transaction not found")

    elif choice == "4":
        transaction_id = int(input("Enter Transaction ID: "))

        result = linear_search(transactions, transaction_id)

        if result:
            print("\nTransaction Found:")
            result.display()
        else:
            print("Transaction not found")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")