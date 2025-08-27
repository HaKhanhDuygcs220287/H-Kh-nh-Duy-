import sys
from collections import deque

# ================== ORDER CLASS ==================
class Order:
    def __init__(self, order_id, customer_name, books):
        self.order_id = order_id
        self.customer_name = customer_name
        self.books = books  # list of book titles
        self.status = "Pending"

    def __repr__(self):
        return f"Order({self.order_id}, {self.customer_name}, Books={self.books}, Status={self.status})"


# ================== STACK (History of Processed Orders) ==================
def stack_demo():
    stack = []
    while True:
        print("\n--- STACK (Order History) ---")
        print("1. Push (add processed order)")
        print("2. Pop (remove last processed order)")
        print("3. View History")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            order_id = input("Enter Order ID: ")
            stack.append(order_id)
            print(f"✅ Added order {order_id} to history stack")
        elif choice == "2":
            if stack:
                print(f"🗑 Removed from history: {stack.pop()}")
            else:
                print("History stack is empty!")
        elif choice == "3":
            print("📜 Current History Stack:", stack)
        elif choice == "0":
            break
        else:
            print("❌ Invalid choice!")


# ================== QUEUE (Pending Orders) ==================
order_queue = deque()

def queue_demo():
    while True:
        print("\n--- QUEUE (Order Processing) ---")
        print("1. Add New Order")
        print("2. Process Next Order")
        print("3. View Pending Orders")
        print("0. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            order_id = input("Enter Order ID: ")
            customer_name = input("Enter Customer Name: ")
            books = input("Enter books (comma separated): ").split(",")
            order = Order(order_id, customer_name, [b.strip() for b in books])
            order_queue.append(order)
            print(f"✅ Order {order_id} added to queue.")

        elif choice == "2":
            if order_queue:
                order = order_queue.popleft()
                print(f"🔄 Processing {order.order_id} for {order.customer_name}")
                order.books = insertion_sort(order.books)
                order.status = "Processed"
                print(f"📚 Sorted Books: {order.books}")
                print(f"✅ Order {order.order_id} completed!")
            else:
                print("❌ No orders in queue!")

        elif choice == "3":
            if order_queue:
                for o in order_queue:
                    print(o)
            else:
                print("No pending orders.")
        elif choice == "0":
            break
        else:
            print("❌ Invalid choice!")


# ================== SORTING (Insertion Sort for books) ==================
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j].lower() > key.lower():  # case-insensitive sort
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def sorting_demo():
    print("\n--- SORTING BOOK TITLES ---")
    books = input("Enter book titles (comma separated): ").split(",")
    books = [b.strip() for b in books]
    print("Original list:", books)
    sorted_books = insertion_sort(books)
    print("Sorted list (alphabetical):", sorted_books)


# ================== SEARCHING (Find Order by ID) ==================
def linear_search(order_list, order_id):
    for i in range(len(order_list)):
        if order_list[i].order_id == order_id:
            return i
    return -1

def searching_demo():
    print("\n--- SEARCHING ORDERS ---")
    if not order_queue:
        print("❌ No orders available for searching.")
        return

    order_id = input("Enter Order ID to search: ")
    idx = linear_search(list(order_queue), order_id)
    if idx != -1:
        print(f"✅ Found Order: {list(order_queue)[idx]}")
    else:
        print(f"❌ Order {order_id} not found.")


# ================== MAIN MENU ==================
def main():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Stack (Order History)")
        print("2. Queue (Order Processing)")
        print("3. Sorting (Books)")
        print("4. Searching (Orders)")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            stack_demo()
        elif choice == "2":
            queue_demo()
        elif choice == "3":
            sorting_demo()
        elif choice == "4":
            searching_demo()
        elif choice == "0":
            print("👋 Exiting program...")
            sys.exit()
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()
