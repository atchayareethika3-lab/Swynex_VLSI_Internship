# Task 02 — Verilog RTL Implementation and Verification

## 1. Objective

To implement and verify a simple digital controller using Verilog HDL. The project uses synthetic CSV input data to test the controller's combinational logic.

## 2. Tools Used

- Verilog HDL
- EDA Playground
- Icarus Verilog 12.0
- Python 3
- Visual Studio Code
- CSV files for test data and validation

## 3. Design Description

The controller produces an output based on four inputs:

- `reset`
- `enable`
- `input_a`
- `input_b`

### Boolean expression

\[
Y = \overline{reset} \cdot enable \cdot input_a \cdot input_b
\]

The output is HIGH only when reset is LOW and all three other inputs are HIGH.

### RTL implementation

The design is implemented as a combinational logic circuit using a continuous assignment statement.

File: `03_Verilog_Design/design.sv`

## 4. Testbench and Simulation

A Verilog testbench was created to verify the controller.

- The testbench reads input combinations from `controller_input.csv`.
- Each row is applied to the DUT (Device Under Test).
- The observed output is compared with the expected output.
- PASS/FAIL results are displayed in the simulator.

### Simulation results

- Total test cases: 16
- Passed: 16
- Failed: 0

All 16 possible binary input combinations were tested.

File: `04_Testbench/testbench.sv`

## 5. Data Validation

A Python script was developed to validate the CSV input data.

Three validation cases were performed:

| Test ID | Test case | Expected result |
|---|---|---|
| T01 | Normal input | Valid binary records accepted |
| T02 | Missing or empty input | Missing input rejected |
| T03 | Constraint violation (`input_a = 2`) | Invalid input rejected |

All three validation cases passed.

File: `05_Validation/validate_data.py`

## 6. Assumptions and Limitations

- Reset is assumed to be active HIGH.
- The design is combinational; no clock or sequential state is specified.
- All controller inputs are single-bit binary signals.
- Missing CSV values and out-of-range numeric values are detected by Python data validation before simulation. They are not directly detected by the 1-bit RTL module.
- The simulation verifies functional behaviour; it does not constitute complete ASIC sign-off or physical implementation.

## 7. Deliverables

- Original CSV datasets
- Working CSV input file
- Verilog RTL source
- Verilog testbench
- Python validation script
- Validation results CSV
- Simulation and validation screenshots

## 8. Conclusion

The digital controller was implemented using Verilog HDL and functionally verified through a CSV-driven testbench. All 16 binary input combinations produced the expected output. Python validation also successfully checked normal input, missing input, and constraint violation cases.