# Python Race Condition Demonstration

This project provides a simple demonstration of a **Race Condition** in Python.

## The Problem
In multithreaded programming, a race condition occurs when multiple threads access and manipulate shared data concurrently. If the OS switches between threads at the "wrong" time, the final state of the data becomes unpredictable.

## How This Demo Works
The script initializes three global variables (`a`, `b`, and `c`) and launches three concurrent threads:
* **Thread 1** expects $a + b = 10$ ($2 + 8$)
* **Thread 2** expects $a + b = 10$ ($3 + 7$)
* **Thread 3** expects $a + b = 10$ ($4 + 6$)

### The "Glitch"
We use `time.sleep(0)` to yield control to the Python interpreter's scheduler. This increases the likelihood that:
1. Thread 1 sets `a = 2`.
2. The system switches to Thread 2, which sets `a = 3`.
3. The system switches back to Thread 1, which sets `b = 8`.
4. Thread 1 calculates `c = a + b`. Because `a` is now `3`, `c` becomes `11`.
5. The `assert` statement fails, crashing the program.

## Execution
Run the script using Python 3:
```bash
python race_condition_demo.py