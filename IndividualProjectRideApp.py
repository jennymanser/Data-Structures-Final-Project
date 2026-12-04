class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, item):
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)


    def _heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2  
            if self.heap[parent] > self.heap[index]:
                self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
                index = parent
            else:
                break

    def extract_min(self):
        if not self.heap:
            raise IndexError("Extract from empty heap")
        min_val = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self._heapify_down(0)
        return min_val

    def _heapify_down(self, index):
        n = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index
            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest != index:
                self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
                index = smallest
            else:
                break

    def __str__(self):
        return str(self.heap)


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class HashMap:
    def __init__(self, capacity=64):
        self.capacity = capacity
        self.table = [None] * self.capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        index = self._hash(key)
        node = self.table[index]
        while node:
            if node.key == key:
                node.value = value
                return
            node = node.next
        new_node = Node(key, value)
        new_node.next = self.table[index]
        self.table[index] = new_node

    def get(self, key):
        index = self._hash(key)
        node = self.table[index]
        while node:
            if node.key == key:
                return node.value
            node = node.next
        return None

class TripNode:
    def __init__(self, trip_data):
        self.data = trip_data
        self.prev = None
        self.next = None

class TripHistory:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, trip_data):
        new_node = TripNode(trip_data)
        if not self.tail:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def to_list(self):
        result, current = [], self.head
        while current:
            result.append(current.data)
            current = current.next
        return result



def merge_sort(arr, key=lambda x: x):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j <len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

if __name__ == "__main__":

    # Test MinHeap
    print("Testing MinHeap:")
    heap = MinHeap()

    heap.insert(10)
    heap.insert(5)
    heap.insert(20)
    heap.insert(2)

    print("Heap:", heap)
    print("Extracted minimum:", heap.extract_min())
    print("Heap after extraction:", heap)

    # Test HashMap
    print("\nTesting HashMap:")
    hashmap = HashMap()

    hashmap.put("name", "Jenny")
    hashmap.put("distance", 10)

    print("Name:", hashmap.get("name"))
    print("distance:", hashmap.get("distance"))

    # Test TripHistory
    print("\nTesting TripHistory:")
    history = TripHistory()

    history.append("Trip 1")
    history.append("Trip 2")
    history.append("Trip 3")

    print("Trip history:", history.to_list())

    # Test Merge Sort
    print("\nTesting Merge Sort:")
    numbers = [8, 3, 6, 1, 9, 2]

    sorted_numbers = merge_sort(numbers)

    print("Original:", numbers)
    print("Sorted:", sorted_numbers)

import tkinter as tk
from tkinter import ttk, messagebox


class RideShare:

    def __init__(self, root):
        self.root = root
        self.root.title("RideShare")
        self.root.geometry("850x600")
        self.root.minsize(700, 500)

        self.heap = MinHeap()
        self.hashmap = HashMap()
        self.history = TripHistory()

        self.setup_styles()
        self.create_gui()

    def setup_styles(self):
     style = ttk.Style()
     style.theme_use("clam")

     style.configure(
        "TNotebook.Tab",
        padding=[15, 8],
        font=("Arial", 11, "bold")
    )

     style.configure(
        "TButton",
        font=("Arial", 10),
        padding=6
    )

    def create_gui(self):

        # Header
        header = tk.Frame(self.root, bg="#29C031", height=90)
        header.pack(fill="x")

        tk.Label(
            header,
            text="RideShare",
            font=("Italic", 65, "bold"),
            bg="#3D1DB1",
            fg="white"
        ).pack(pady=(40, 3))

        tk.Label(
            header,
            text="Let us pick you up!",
            font=("Arial", 25),
            fg="#2776d6"
        ).pack()

        # Notebook tabs
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=15, pady=15)

        self.heap_tab = ttk.Frame(self.tabs, padding=15)
        self.hash_tab = ttk.Frame(self.tabs, padding=15)
        self.history_tab = ttk.Frame(self.tabs, padding=15)
        self.sort_tab = ttk.Frame(self.tabs, padding=15)

        self.tabs.add(self.heap_tab, text="Request a Ride")
        self.tabs.add(self.hash_tab, text="Driver Records")
        self.tabs.add(self.history_tab, text="Trip History")
        self.tabs.add(self.sort_tab, text="Records Search")

        self.create_heap_tab()
        self.create_hash_tab()
        self.create_history_tab()
        self.create_sort_tab()



    def create_heap_tab(self):

        tk.Label(
            self.heap_tab,
            text="Ride List",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            self.heap_tab,
            text="Enter time of Pick Up:"
        ).pack(anchor="w")

        self.heap_entry = tk.Entry(self.heap_tab, width=35)
        self.heap_entry.pack(anchor="w", pady=5)

        buttons = tk.Frame(self.heap_tab)
        buttons.pack(anchor="w", pady=10)

        tk.Button(
            buttons,
            text="Submit",
            command=self.heap_insert
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Get Next Rider",
            command=self.heap_extract
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Clear",
            command=self.heap_clear
        ).pack(side="left", padx=5)

        tk.Label(
            self.heap_tab,
            text="Priority Queue:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(20, 5))

        self.heap_output = tk.Text(
            self.heap_tab,
            height=8,
            font=("Consolas", 12),
            state="disabled"
        )
        self.heap_output.pack(fill="x")

        self.heap_status = tk.Label(
            self.heap_tab,
            text="Ready"
        )
        self.heap_status.pack(anchor="w", pady=10)

    def heap_insert(self):
        try:
            number = float(self.heap_entry.get())

            if number.is_integer():
                number = int(number)

            self.heap.insert(number)
            self.heap_entry.delete(0, tk.END)

            self.update_heap_display()
            self.heap_status.config(
                text=f"Successfully inserted: {number}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number."
            )

    def heap_extract(self):
        try:
            minimum = self.heap.extract_min()

            self.update_heap_display()
            self.heap_status.config(
                text=f"Extracted minimum: {minimum}"
            )

        except IndexError:
            messagebox.showwarning(
                "Empty Heap",
                "There are no elements to extract."
            )

    def heap_clear(self):
        self.heap.heap.clear()
        self.update_heap_display()
        self.heap_status.config(text="Heap cleared.")

    def update_heap_display(self):
        self.heap_output.config(state="normal")
        self.heap_output.delete("1.0", tk.END)
        self.heap_output.insert(
            tk.END, str(self.heap)
        )
        self.heap_output.config(state="disabled")

    # Hash Map

    def create_hash_tab(self):

        tk.Label(
            self.hash_tab,
            text="Driver Records",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(self.hash_tab, text="Driver ID:").pack(anchor="w")

        self.key_entry = tk.Entry(self.hash_tab, width=40)
        self.key_entry.pack(anchor="w", pady=5)

        tk.Label(self.hash_tab, text="Value:").pack(anchor="w")

        self.value_entry = tk.Entry(self.hash_tab, width=40)
        self.value_entry.pack(anchor="w", pady=5)

        buttons = tk.Frame(self.hash_tab)
        buttons.pack(anchor="w", pady=10)

        tk.Button(
            buttons,
            text="Submit",
            command=self.hash_put
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Get Value",
            command=self.hash_get
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Show All",
            command=self.hash_show
        ).pack(side="left", padx=5)

        tk.Label(
            self.hash_tab,
            text="All Driver Records:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(15, 5))

        self.hash_output = tk.Text(
            self.hash_tab,
            height=10,
            font=("Consolas", 11),
            state="disabled"
        )
        self.hash_output.pack(fill="both", expand=True)

    def hash_put(self):
        key = self.key_entry.get().strip()
        value = self.value_entry.get().strip()

        if not key or not value:
            messagebox.showwarning(
                "Missing Input",
                "Please enter both key and value."
            )
            return

        self.hashmap.put(key, value)

        self.key_entry.delete(0, tk.END)
        self.value_entry.delete(0, tk.END)

        self.hash_show()

    def hash_get(self):
        key = self.key_entry.get().strip()

        if not key:
            messagebox.showwarning(
                "Missing Key",
                "Please enter a key."
            )
            return

        value = self.hashmap.get(key)

        if value is None:
            messagebox.showinfo(
                "Result",
                f"Key '{key}' was not found."
            )
        else:
            messagebox.showinfo(
                "Result",
                f"Key: {key}\nValue: {value}"
            )

    def hash_show(self):
        self.hash_output.config(state="normal")
        self.hash_output.delete("1.0", tk.END)

        items = self.hashmap.items()

        if not items:
            self.hash_output.insert(
                tk.END, "Hash Map is empty."
            )
        else:
            for key, value in items:
                self.hash_output.insert(
                    tk.END, f"{key} : {value}\n"
                )

        self.hash_output.config(state="disabled")


    def create_history_tab(self):

        tk.Label(
            self.history_tab,
            text="Trip History Management",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            self.history_tab,
            text="Enter trip details:"
        ).pack(anchor="w")

        self.trip_entry = tk.Entry(
            self.history_tab,
            width=50
        )
        self.trip_entry.pack(anchor="w", pady=5)

        buttons = tk.Frame(self.history_tab)
        buttons.pack(anchor="w", pady=10)

        tk.Button(
            buttons,
            text="Add Trip",
            command=self.add_trip
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="View History",
            command=self.show_history
        ).pack(side="left", padx=5)

        tk.Label(
            self.history_tab,
            text="Your Trips:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(15, 5))

        self.history_output = tk.Text(
            self.history_tab,
            height=12,
            font=("Arial", 11),
            state="disabled"
        )
        self.history_output.pack(fill="both", expand=True)

    def add_trip(self):
        trip = self.trip_entry.get().strip()

        if not trip:
            messagebox.showwarning(
                "Missing Input",
                "Please enter trip details."
            )
            return

        self.history.append(trip)
        self.trip_entry.delete(0, tk.END)

        self.show_history()

    def show_history(self):
        trips = self.history.to_list()

        self.history_output.config(state="normal")
        self.history_output.delete("1.0", tk.END)

        if not trips:
            self.history_output.insert(
                tk.END, "No trips recorded yet."
            )
        else:
            for index, trip in enumerate(trips, start=1):
                self.history_output.insert(
                    tk.END, f"{index}. {trip}\n"
                )

        self.history_output.config(state="disabled")

    def create_sort_tab(self):

        tk.Label(
            self.sort_tab,
            text="Search Recods by distance or Driver Rating",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=10)

        tk.Label(
            self.sort_tab,
            text="Enter numbers separated by commas:"
        ).pack(anchor="w")

        self.sort_entry = tk.Entry(
            self.sort_tab,
            width=65
        )
        self.sort_entry.pack(anchor="w", pady=10)

        self.sort_entry.insert(
            0, "8, 3, 6, 1, 9, 2"
        )

        buttons = tk.Frame(self.sort_tab)
        buttons.pack(anchor="w", pady=5)

        tk.Button(
            buttons,
            text="Sort Numbers",
            command=self.sort_numbers
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Clear",
            command=self.clear_sort
        ).pack(side="left", padx=5)

        tk.Label(
            self.sort_tab,
            text="Sorting Results:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(20, 5))

        self.sort_output = tk.Text(
            self.sort_tab,
            height=10,
            font=("Consolas", 12),
            state="disabled"
        )
        self.sort_output.pack(fill="both", expand=True)

    def sort_numbers(self):
        try:
            text = self.sort_entry.get()

            numbers = [
                float(item.strip())
                for item in text.split(",")
                if item.strip()
            ]

            if not numbers:
                raise ValueError

            original = numbers.copy()
            sorted_numbers = merge_sort(numbers)

            self.sort_output.config(state="normal")
            self.sort_output.delete("1.0", tk.END)

            self.sort_output.insert(
                tk.END,
                f"Original Numbers:\n{original}\n\n"
                f"Sorted Numbers:\n{sorted_numbers}\n\n"
                f"Number of Elements: {len(numbers)}"
            )

            self.sort_output.config(state="disabled")

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter valid numbers separated by commas."
            )

    def clear_sort(self):
        self.sort_entry.delete(0, tk.END)
        self.sort_output.config(state="normal")
        self.sort_output.delete("1.0", tk.END)
        self.sort_output.config(state="disabled")



if __name__ == "__main__":
    root = tk.Tk()
    app = RideShare(root)
    root.mainloop()

