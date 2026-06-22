import csv
import time
import copy
import sys

# Increase recursion depth for Quick Sort on larger datasets if needed
sys.setrecursionlimit(2000)

# =====================================================================
# 1. THE FIVE SORTING ALGORITHMS (Descending Order: High to Low Grades)
# Data structure: Each element is a list/tuple -> [Name, Grade]
# =====================================================================

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Sort descending: swap if the current grade is less than the next grade
            if arr[j][1] < arr[j + 1][1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Sort descending: move elements smaller than key.grade one position ahead
        while j >= 0 and arr[j][1] < key[1]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j][1] > arr[max_idx][1]:
                max_idx = j
        arr[i], arr[max_idx] = arr[max_idx], arr[i]
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        # Sort descending
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]
        # Sort descending: higher grades go left, lower/equal go right
        greater = [x for x in arr[1:] if x[1] > pivot[1]]
        less = [x for x in arr[1:] if x[1] <= pivot[1]]
        return quick_sort(greater) + [pivot] + quick_sort(less)

# =====================================================================
# 2. FILE LOADING UTILITY
# =====================================================================

def load_dataset_from_csv(filename):
    dataset = []
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader) # Skip the header row ("Name", "Grade")
            for row in reader:
                if row:
                    name = row[0]
                    grade = float(row[1]) # Convert grade string to float for accurate sorting
                    dataset.append([name, grade])
        return dataset
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}'. Please run csvgen.py first.")
        return None

# =====================================================================
# 3. BENCHMARKING ENGINE
# =====================================================================

def benchmark_algorithm(sort_func, dataset):
    # Perform a deep copy so each algorithm runs on the exact same randomized raw data
    data_copy = copy.deepcopy(dataset)
    
    # Track time in milliseconds using high-precision performance counter
    start_time = time.perf_counter()
    sorted_data = sort_func(data_copy)
    end_time = time.perf_counter()
    
    execution_time_ms = (end_time - start_time) * 1000
    return execution_time_ms, sorted_data

# =====================================================================
# 4. EXPERIMENT EXECUTION
# =====================================================================

def main():
    print("Loading datasets...")
    small_data = load_dataset_from_csv("students_30.csv")
    large_data = load_dataset_from_csv("students_550.csv")
    
    if small_data is None or large_data is None:
        return

    algorithms = {
        "Bubble Sort": bubble_sort,
        "Insertion Sort": insertion_sort,
        "Selection Sort": selection_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }
    
    results = {}
    
    print("Running performance benchmarks...\n")
    for name, sort_func in algorithms.items():
        time_small, _ = benchmark_algorithm(sort_func, small_data)
        time_large, _ = benchmark_algorithm(sort_func, large_data)
        results[name] = {"Small": time_small, "Large": time_large}
        
    # Print out the structured comparative performance table
    print("=" * 75)
    print(f"{'Sorting Algorithm':<20} | {'Small Dataset (30) (ms)':<23} | {'Large Dataset (550) (ms)':<24}")
    print("=" * 75)
    for algo, times in results.items():
        print(f"{algo:<20} | {times['Small']:<23.4f} | {times['Large']:<24.4f}")
    print("=" * 75)

if __name__ == "__main__":
    main()