import threading
import time


# Factorial Function
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    print(f"Factorial of {n} = {result}")


# Numbers to calculate
numbers = [5, 10, 15, 20]


while True:
    print("\n===== Multithreading System =====")
    print("1. Single Thread Execution")
    print("2. Multithreading Execution")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        start = time.time()

        for num in numbers:
            factorial(num)

        end = time.time()

        print("Single Thread Time:", end - start)

    elif choice == "2":

        threads = []

        start = time.time()

        for num in numbers:
            t = threading.Thread(target=factorial, args=(num,))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        end = time.time()

        print("Multithreading Time:", end - start)

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")