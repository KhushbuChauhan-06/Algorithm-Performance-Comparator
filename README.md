# 🚀 Code Performance & Complexity Analyzer

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Algorithms](https://img.shields.io/badge/Algorithms-Performance%20Analysis-green)
![Status](https://img.shields.io/badge/Project-Active-success)

A Python-based tool that analyzes **algorithm performance and code complexity**.

This project allows users to:

- Compare execution performance of sorting algorithms
- Analyze code structure to estimate time complexity
- Visualize algorithm performance using graphs
- Store benchmarking results for analysis

---

# 📊 Features

### ✅ Algorithm Performance Comparison

Compare execution time of:

- Bubble Sort
- Merge Sort
- Quick Sort

---

### ✅ Code Complexity Analyzer

Analyze user-provided code to estimate:

- Number of loops
- Nested loops
- Estimated time complexity

Example input:

```python
for i in range(n):
    for j in range(n):
        print(i, j)
```

Output:

```
Loops detected: 2
Estimated Time Complexity: O(n^2)
```

---

### 📈 Performance Visualization

The system generates graphs showing algorithm performance differences.

- X-axis → Algorithms
- Y-axis → Execution Time

---

# 🏗 Project Structure

```
Algorithm-Performance-Comparator
│
├── algorithms
│   ├── bubble_sort.py
│   ├── merge_sort.py
│   └── quick_sort.py
│
├── analyzer
│   ├── complexity_detector.py
│   └── loop_parser.py
│
├── utils
│   ├── generator.py
│   └── timer.py
│
├── visualization
│   └── plot_graph.py
│
├── results
│   └── performance_results.csv
│
├── comparator.py
├── main.py
├── README.md
└── requirements.txt
```

---

# ⚙️ Technologies Used

- Python
- Matplotlib
- Regex-based code parsing
- CSV file handling

---

# ▶️ How to Clone and Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/KhushbuChauhan-06/Algorithm-Performance-Comparator.git
```

---

### 2️⃣ Navigate to the Project Folder

```bash
cd Algorithm-Performance-Comparator
```

---

### 3️⃣ (Optional) Create Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Mac / Linux**

```bash
source .venv/bin/activate
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Run the Program

```bash
python main.py
```

---

# 🖥 Program Menu

When the program runs, you will see:

```
Code Performance Analyzer
-------------------------
1 → Analyze Code Complexity
2 → Compare Algorithm Performance
```

Choose an option to perform complexity analysis or performance benchmarking.

---

# 📁 Output

Benchmark results are stored in:

```
results/performance_results.csv
```

Graphs are displayed automatically during execution.

---

# 🎯 Learning Outcomes

This project demonstrates:

- Algorithm time complexity analysis
- Performance benchmarking
- Static code analysis
- Data visualization with Python

---

# 👩‍💻 Author

**Khushbu Chauhan**

B.Tech Information Technology  
GitHub: https://github.com/KhushbuChauhan-06