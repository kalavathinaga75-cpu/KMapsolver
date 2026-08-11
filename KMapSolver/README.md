
# K-Map Solver

A Python-based Karnaugh Map solver for simplifying Boolean logic expressions
using 2, 3, and 4 variables.

## Features

- 2-variable K-Map
- 3-variable K-Map
- 4-variable K-Map
- Gray-code K-Map layout
- Minterm input
- Don't-care conditions
- Input validation
- Automatic Boolean minimization
- Group information
- Verilog HDL generation
- Automated unit tests
- CustomTkinter graphical interface

## Technologies

- Python
- CustomTkinter
- Pytest
- Verilog HDL

## Project Structure

```text
KMapSolver/
│
├── main.py
├── solver.py
├── verilog_generator.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── __init__.py
│   └── kmap_gui.py
│
└── tests/
    ├── __init__.py
    └── test_solver.py

How It Works

User Input
    ↓
Input Validation
    ↓
K-Map Generation
    ↓
Prime Implicant Generation
    ↓
Minimum Cover Selection
    ↓
Simplified Boolean Expression
    ↓
Verilog HDL Generation

Installation

Clone the repository:

git clone <your-repository-url>
cd KMapSolver

Install dependencies:

pip install -r requirements.txt

Run the Application

python main.py

Example

For:

Variables: 4
Minterms: 0,2,8,10
Don't-Cares: 1,3,9,11

The solver determines the minimized Boolean expression and can generate corresponding Verilog HDL.

Testing

Run:

python -m pytest

Current test suite:

8 passed

Verilog HDL

The project can convert a simplified Boolean expression into synthesizable Verilog assignment syntax.

Example:

F = A'B + CD'

becomes:

assign F = ~A & B | C & ~D;

Engineering Concepts Demonstrated

Boolean algebra

Karnaugh Map minimization

Prime implicants

Minimum cover selection

Don't-care optimization

Digital logic design

Algorithm implementation

Python software architecture

Verilog HDL

Automated testing


Future Improvements

5-variable K-Map support

POS simplification

Truth-table generation

Logic-gate diagram generation

FPGA synthesis integration


 