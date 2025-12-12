import timeit
import csv
import os
import random
import string
from custom_csv import CustomCsvReader, CustomCsvWriter
# --- Configuration ---
FILENAME = "benchmark_data.csv"
ROWS = 10000  # Requirement: at least 10,000 rows
COLS = 5      # Requirement: at least 5 columns
ITERATIONS = 5
def generate_fake_data(rows, cols):
    """Generates a list of lists with sample data including edge cases."""
    data = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            # 10% chance of including edge cases to test escaping
            case = random.random()
            if case < 0.1:
                content = f'Data,"with",{random.randint(1, 100)}'
            elif case < 0.2:
                content = "Line\nBreak"
            else:
                # Random alphanumeric string
                content = ''.join(random.choices(string.ascii_letters, k=8))
            row.append(content)
        data.append(row)
    return data

print(f"Generating synthetic dataset ({ROWS} rows)...")
TEST_DATA = generate_fake_data(ROWS, COLS)

def test_custom_writer():
    with open(FILENAME, 'w', encoding='utf-8') as f:
        writer = CustomCsvWriter(f)
        writer.writerows(TEST_DATA)

def test_builtin_writer():
    with open(FILENAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(TEST_DATA)

def test_custom_reader():
    with open(FILENAME, 'r', encoding='utf-8') as f:
        reader = CustomCsvReader(f)
        for row in reader:
            pass # Consume the iterator

def test_builtin_reader():
    with open(FILENAME, 'r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            pass

# --- Execution ---
print("\n--- Starting Benchmarks ---")
print(f"Dataset: {ROWS} rows x {COLS} columns")
print(f"Iterations per test: {ITERATIONS}")
print("-" * 40)

# Write Benchmarks
custom_write_time = timeit.timeit(test_custom_writer, number=ITERATIONS)
builtin_write_time = timeit.timeit(test_builtin_writer, number=ITERATIONS)

print(f"Custom Writer Avg Time:  {custom_write_time/ITERATIONS:.4f} seconds")
print(f"Built-in Writer Avg Time: {builtin_write_time/ITERATIONS:.4f} seconds")
print(f"Ratio: Custom is {custom_write_time/builtin_write_time:.2f}x slower")

print("-" * 40)

# Read Benchmarks
custom_read_time = timeit.timeit(test_custom_reader, number=ITERATIONS)
builtin_read_time = timeit.timeit(test_builtin_reader, number=ITERATIONS)

print(f"Custom Reader Avg Time:  {custom_read_time/ITERATIONS:.4f} seconds")
print(f"Built-in Reader Avg Time: {builtin_read_time/ITERATIONS:.4f} seconds")
print(f"Ratio: Custom is {custom_read_time/builtin_read_time:.2f}x slower")

# Clean up
try:
    os.remove(FILENAME)
except OSError:
    pass