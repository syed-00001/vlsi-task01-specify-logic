# Task 01: Specify Logic

All data is synthetic practice data.

## Logic
Y = (NOT reset) AND enable AND input_a AND input_b

Y is 1 only for T08. The rule was derived from the 16 supplied expected outputs.

## Clock and reset assumptions
- The logic is combinational: no clock, flip-flops or stored state.
- reset is active-high, level-sensitive, and has priority over enable, A and B. It acts without a clock edge.
- enable is active-high. When it is 0, Y is 0.
- Inputs must be 0 or 1. Missing or other values are rejected by the validation script, not replaced.
- The testbench changes inputs every 10 ns. This is a simulation step, not a clock or a timing claim.

## Truth table
| Case | reset | enable | A | B | Y |
|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 |
| T02 | 0 | 0 | 0 | 1 | 0 |
| T03 | 0 | 0 | 1 | 0 | 0 |
| T04 | 0 | 0 | 1 | 1 | 0 |
| T05 | 0 | 1 | 0 | 0 | 0 |
| T06 | 0 | 1 | 0 | 1 | 0 |
| T07 | 0 | 1 | 1 | 0 | 0 |
| T08 | 0 | 1 | 1 | 1 | 1 |
| T09 | 1 | 0 | 0 | 0 | 0 |
| T10 | 1 | 0 | 0 | 1 | 0 |
| T11 | 1 | 0 | 1 | 0 | 0 |
| T12 | 1 | 0 | 1 | 1 | 0 |
| T13 | 1 | 1 | 0 | 0 | 0 |
| T14 | 1 | 1 | 0 | 1 | 0 |
| T15 | 1 | 1 | 1 | 0 | 0 |
| T16 | 1 | 1 | 1 | 1 | 0 |

## Validation
| Test | Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal input | 1 | 1 | PASS |
| T02 | Missing or empty input | REJECTED: missing input_a | REJECTED: missing input_a | PASS |
| T03 | Constraint violation | REJECTED: input_a must be 0 or 1 | REJECTED: input_a must be 0 or 1 | PASS |

Full log: evidence/test_log.txt (all 16 rows checked).

## Workflow (original to output)
1. input/ holds unchanged copies of the supplied CSV files. synthetic-invalid-inputs.csv was added for T02 and T03.
2. src/validate.py checks coverage, applies the logic and compares it with expected_output.
3. It writes output/truth-table.csv, output/validation-results.csv and evidence/test_log.txt.

Changes to the data: expected_output was not edited. The truth table renames the computed result to output_y.

## Tools and reproduction
Python 3, standard library only. From the task01 folder: `python3 src/validate.py`

src/controller.v and src/controller_tb.v describe the same logic in Verilog. They were simulated with Icarus Verilog (-Wall -g2012) on EDA Playground: all 16 combinations, errors=0.
Screenshots: evidence/verilog-sim-part1.png and evidence/verilog-sim-part2.png.
The run showed an inherited-timescale warning for controller; the simulation completed normally.

## Limitations
- The three validation cases come from the Python script. The Verilog simulation covers the 16 valid combinations only.
- Nothing was tested on hardware.
- Input rejection is done by the script. A hardware circuit cannot detect a missing value this way.
- No timing, synthesis, glitch or power analysis was done.
