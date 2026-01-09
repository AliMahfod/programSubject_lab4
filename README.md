# Factorial Benchmark: Recursive vs Iterative

**Discipline:** Programming with Python  
**Student:** Ali Mahfod  

---

## 1. Purpose of the Lab

The goal of this lab is to compare the performance of two implementations of the factorial function:

- Recursive implementation
- Iterative (loop-based) implementation

The comparison is performed using the `timeit` module, and the results are visualized with `matplotlib` to show how execution time depends on the input size.

---

## 2. Implemented Functions

Two functions were implemented:

- `fact_recursive(n)` — computes factorial using recursion
- `fact_iterative(n)` — computes factorial using a loop

Both functions:
- Accept a non-negative integer `n`
- Return `n!`
- Include proper type annotations and PEP-257 docstrings

---

## 3. Benchmark Methodology

To ensure a fair and clean benchmark:

- A **fixed set of input values** was used for all tests  
- Each measurement benchmarks **a single function call**
- Each test is repeated multiple times
- The final result is the **average execution time**
- The same parameters are used for both implementations

Benchmark parameters:
- Input values: from 10 to 290 with step 10
- Repeats: 5
- Calls per repeat: 10,000

---

## 4. Visualization of Results

The figure below shows the dependency of execution time on the input value `n`.

- X-axis: input value `n`
- Y-axis: average execution time (seconds)

![Factorial Benchmark](factorial_benchmark.png)

---

## 5. Analysis of Results

- The **iterative implementation** is consistently faster than the recursive one.
- The **recursive implementation** shows higher execution time due to:
  - function call overhead
  - stack frame management
- As `n` increases, the performance gap becomes more noticeable.
- Minor spikes in execution time are normal and caused by:
  - large integer arithmetic
  - system and memory effects

---

## 6. Conclusion

The experiment confirms that:

- Both implementations have linear time complexity in theory.
- In practice, the **iterative factorial is more efficient in Python**.
- Recursion introduces additional overhead, making it slower for large inputs.

For performance-critical code, the iterative approach is preferred.

---

## 7. Tools Used

- Python 3
- `timeit` — performance measurement
- `matplotlib` — visualization
