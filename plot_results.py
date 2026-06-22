import matplotlib.pyplot as plt

# Your exact execution times for the Large Dataset (550 records)
algorithms = ['Bubble Sort', 'Insertion Sort', 'Selection Sort', 'Merge Sort', 'Quick Sort']
times_large = [11.1352, 5.0480, 5.6830, 0.6491, 0.5567]

plt.figure(figsize=(10, 6))
bars = plt.bar(algorithms, times_large, color=['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#3498db'])

plt.title('Algorithm Execution Time Comparison (550 Student Records)', fontsize=14, fontweight='bold')
plt.xlabel('Sorting Algorithm', fontsize=12)
plt.ylabel('Execution Time (milliseconds)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add time values on top of each bar
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval + 0.2, f"{yval:.4f} ms", ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('sorting_performance_chart.png')
plt.show()