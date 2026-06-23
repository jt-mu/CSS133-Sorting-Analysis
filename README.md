# CSS133: Sorting Algorithms for Student Grading

An empirical performance analysis evaluating and benchmarking five fundamental sorting algorithms under different dataset scales to optimize administrative workflows for a school registrar's office.

## 👥 Project Contributors (Group 8)
* **Apacible, Enegue Eoghan L.**
* **Aquino, Eugene Rosario**
* **Cantalejo, Joven Terence**
* **Endaya, DL Lhenson**
* **Villegas, Ville Nerizon Jr.**

---

## 📊 Benchmarking Results

The primary metric evaluated was execution time (measured in milliseconds), comparing $O(N^2)$ algorithms against $O(N \log N)$ divide-and-conquer strategies.

| Sorting Algorithm | Small Dataset (30 Records) | Large Dataset (550 Records) |
| :--- | :---: | :---: |
| **Bubble Sort** | 0.0360 ms | 11.1352 ms |
| **Insertion Sort** | 0.0178 ms | 5.0480 ms |
| **Selection Sort** | 0.0219 ms | 5.6830 ms |
| **Merge Sort** | 0.0288 ms | 0.6491 ms |
| **Quick Sort** | 0.0245 ms | 0.5567 ms |

### Key Observations
* **Small Scale (30 Records):** All algorithms perform instantaneously ($< 0.05$ ms). **Insertion Sort** exhibits the lowest overhead for small, localized class sections.
* **Large Scale (550 Records):** As the data scales up to simulate a full academic batch, the performance gap widens drastically. **Quick Sort** outpaced Bubble Sort by roughly **20x**, maintaining highly efficient sub-millisecond sorting speeds ($0.5567$ ms).

---
