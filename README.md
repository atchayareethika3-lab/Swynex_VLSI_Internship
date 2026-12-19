# Swynex VLSI Internship — Task 01
## Digital Controller: Logic Specification and Validation

### 1. Project Overview
This project implements and validates a simulated digital controller using Boolean logic.

### 2. Inputs and Output
- Inputs: reset, enable, input_a, input_b
- Output: Y

All inputs are expected to be binary values (0 or 1).

### 3. Logic Specification
Boolean expression:

Y = NOT(reset) AND enable AND input_a AND input_b

The output becomes 1 only when reset = 0, enable = 1, input_a = 1, and input_b = 1.

### 4. Design Assumptions
- Reset is assumed to be active-high.
- No clock, stored state, or feedback behaviour is specified in the supplied dataset.
- A combinational implementation is used based on the supplied truth table.
- These are assumptions inferred from the practice dataset, not confirmed hardware specifications.

### 5. Tools Used
- Visual Studio Code
- Python
- Python CSV module
- CircuitVerse

### 6. Verification and Validation
- All 16 supplied input combinations were checked using Python.
- The calculated outputs matched the supplied expected outputs.
- Three additional synthetic tests were performed:
  - Normal input
  - Missing input
  - Constraint violation

### 7. Limitations
- This is a simulated practice project, not a physical hardware implementation.
- Timing, propagation delay, power consumption, and physical design were not evaluated.
- The sequential behaviour of the intended controller cannot be determined from the supplied dataset.

### 8. Reproducibility
Run the following commands from the project root folder:

`python 02_Working_Files/analyze_data.py`

`python 02_Working_Files/validate_inputs.py`

Original input files are preserved in `01_Original_Data`. Working files and validation outputs are stored separately.
