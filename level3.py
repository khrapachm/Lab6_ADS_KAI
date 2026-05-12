import time
import random
import matplotlib.pyplot as plt

def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

def measure_time(data, name):
    arr_copy = data.copy()
    start_time = time.perf_counter()
    selection_sort(arr_copy)
    end_time = time.perf_counter()
    
    exec_time = end_time - start_time
    print(f"Час виконання ({name}): {exec_time:.4f} секунд")
    return exec_time

def main():
    N = 10000
    print(f"Формування наборів даних розміром {N} елементів...\n")

    best_case_data = list(range(1, N + 1))
    random.seed(42) 
    average_case_data = [random.randint(1, N) for _ in range(N)]

    worst_case_data = list(range(N, 0, -1))

    # Вимірювання часу
    print("Виконання алгоритмів...")
    time_best = measure_time(best_case_data, "Відсортований")
    time_avg = measure_time(average_case_data, "Випадковий")
    time_worst = measure_time(worst_case_data, "Зворотний")

    # Підготовка даних для графіка
    cases = ['Найкращий\n(Відсортований)', 'Середній\n(Випадковий)', 'Найгірший\n(Зворотний)']
    times = [time_best, time_avg, time_worst]

    # Побудова графіка
    plt.figure(figsize=(9, 6))
    
    # Використовуємо стовпчасту діаграму (Bar chart), оскільки категорії дискретні
    bars = plt.bar(cases, times, color=['#4CAF50', '#FFC107', '#F44336'], edgecolor='black')
    
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + (max(times)*0.01), 
                 f'{yval:.4f} с', ha='center', va='bottom', fontweight='bold')

    plt.title(f'Залежність часу виконання від початкового розташування даних (N={N})', pad=20)
    plt.ylabel('Час виконання (секунди)')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    min_t = min(times)
    max_t = max(times)
    plt.ylim(min_t * 0.9, max_t * 1.1)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()