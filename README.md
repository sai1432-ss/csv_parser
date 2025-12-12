# Custom CSV Parser Project
## 📖 Project Overview
This project is a robust, low-level implementation of a CSV (Comma-Separated Values) Reader and Writer in Python. It was built from scratch without relying on Python's standard `csv` library for parsing logic.

The primary objective was to demonstrate a deep understanding of:
* **File I/O Streams:** Efficiently reading files character-by-character to handle large datasets.
* **State Machine Logic:** Implementing a finite state machine to correctly parse complex edge cases, such as quoted fields, escaped quotes (`""`), and embedded newlines.
* **Data Serialization:** Manually formatting data into valid CSV strings with correct escaping rules.
* **Performance Benchmarking:** Quantitatively comparing custom logic against optimized standard libraries.

## 📂 Project Structure
The repository is organized as follows:

* `custom_csv.py`: Contains the core `CustomCsvReader` and `CustomCsvWriter` classes.
* `benchmark.py`: A performance test script that generates synthetic data and compares this  custom implementation against Python's standard library.
* `requirements.txt`: Lists project dependencies (Standard Library only).
* `README.md`: Documentation and analysis.

### Installation
1.  Clone this repository or download the source files.
2.  Ensure `custom_csv.py` and `benchmark.py` are in the same directory.


## 📂 Project Structure
.
├── custom_csv.py       # The core logic (Reader & Writer classes)
├── benchmark.py        # Performance test script (Generates data & runs comparison)
├── requirements.txt    # Dependency information
└── README.md           # Project documentation
