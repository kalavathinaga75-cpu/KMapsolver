from solver import solve_kmap
from verilog_generator import expression_to_verilog, generate_verilog

def test_four_variable_basic():
    expression, groups = solve_kmap(
        [0, 1, 2, 3],
        [],
        4
    )

    assert expression == "F = A'B'"
    assert len(groups) >= 1


def test_four_variable_group():
    expression, groups = solve_kmap(
        [0, 1, 2, 3, 4, 5, 6, 7],
        [],
        4
    )

    assert expression == "F = A'"
    assert len(groups) >= 1


def test_dont_care():
    expression, groups = solve_kmap(
        [0, 2, 8, 10],
        [1, 3, 9, 11],
        4
    )

    assert expression == "F = B'"
    assert len(groups) >= 1


def test_all_minterms():
    expression, groups = solve_kmap(
        list(range(16)),
        [],
        4
    )

    assert expression == "F = 1"


def test_no_minterms():
    expression, groups = solve_kmap(
        [],
        [],
        4
    )

    assert expression == "F = 0"
    assert groups == []


def test_three_variable():
    expression, groups = solve_kmap(
        [0, 1, 2, 3],
        [],
        3
    )

    assert expression == "F = A'"
    assert len(groups) >= 1
    from verilog_generator import expression_to_verilog, generate_verilog


def test_verilog_expression():
    result = expression_to_verilog("F = A'B + CD'")

    expected = "assign F = ~A & B | C & ~D;"

    assert result == expected

def test_verilog_module():
    result = generate_verilog("F = A'", 4)

    assert "module kmap_solution" in result
    assert "assign F = ~A;" in result
    assert "endmodule" in result