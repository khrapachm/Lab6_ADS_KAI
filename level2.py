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

def selection_sort_array(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def measure_time(n):
    base_data = [random.randint(1, 10000) for _ in range(n)]

    arr = base_data.copy()
    
    sll = SinglyLinkedList()
    for item in base_data:
        sll.append(item)

    start_arr = time.perf_counter()
    selection_sort_array(arr)
    time_arr = time.perf_counter() - start_arr
    start_sll = time.perf_counter()
    sll.selection_sort()
    time_sll = time.perf_counter() - start_sll

    return time_arr, time_sll


def main():
    N = 100
    sizes = [N, N**2]
    
    times_array = []
    times_list = []

    print("===== ПОРІВНЯННЯ ЧАСУ СОРТУВАННЯ ВИБІРКОЮ =====")
    print("Алгоритм: Сортування вибіркою O(N^2)")
    print("Розмір 1 000 000 елементів потребує ~1 трильйон операцій")
    print("і може тривати дуже довго (годинами).\n")

    for size in sizes:
        print(f"Розмір набору: {size} елементів...")
        t_arr, t_sll = measure_time(size)
        times_array.append(t_arr)
        times_list.append(t_sll)
        print(f" -> Масив:  {t_arr:.4f} секунд")
        print(f" -> Список: {t_sll:.4f} секунд\n")

    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times_array, marker='o', linestyle='-', color='blue', linewidth=2, label='Одновимірний масив')
    plt.plot(sizes, times_list, marker='s', linestyle='--', color='red', linewidth=2, label='Односпрямований список')
    
    plt.title('Порівняння часу сортування вибіркою (Масив vs Зв\'язний список)')
    plt.xlabel('Кількість елементів (N)')
    plt.ylabel('Час виконання (секунди)')
    plt.grid(True, which="both", linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.xscale('log')
    plt.yscale('log')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()