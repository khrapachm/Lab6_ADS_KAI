import time
import random
import matplotlib.pyplot as plt

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def selection_sort(self):
        curr = self.head
        while curr:
            min_node = curr
            runner = curr.next
            
            while runner:
                if runner.data < min_node.data:
                    min_node = runner
                runner = runner.next
            curr.data, min_node.data = min_node.data, curr.data
            curr = curr.next

def measure_time(n):
    sll = SinglyLinkedList()
    for _ in range(n):
        sll.append(random.randint(1, 10000))
    
    start_time = time.perf_counter()
    sll.selection_sort()
    end_time = time.perf_counter()
    
    return end_time - start_time

def main():
    N = 100
    sizes = [N, N**2, N**3] 
    times = []

    for size in sizes:
        print(f"Генерація та сортування {size} елементів...")
        
        if size >= 1000000:
            print("  Сортування 1 000 000 елементів методом вибірки займе дуже багато часу.")
            times.append(None)
            continue
            
        exec_time = measure_time(size)
        times.append(exec_time)
        print(f"  -> Час виконання: {exec_time:.4f} секунд")

    plot_sizes = [s for s, t in zip(sizes, times) if t is not None]
    plot_times = [t for t in times if t is not None]

    plt.figure(figsize=(8, 5))
    plt.plot(plot_sizes, plot_times, marker='o', linestyle='-', color='b', linewidth=2)
    plt.title('Залежність часу сортування вибіркою від розміру списку')
    plt.xlabel('Кількість елементів (N)')
    plt.ylabel('Час виконання (секунди)')
    plt.grid(True, linestyle='--', alpha=0.7)
    
    if len(plot_sizes) > 1 and max(plot_sizes) >= 10000:
        plt.xscale('log')
        plt.yscale('log')
        plt.title('Залежність часу')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()