def expression_to_verilog(expression):
    """
    Convert the solver's Boolean expression into Verilog syntax.

    Example:
        F = A'B + CD'
        becomes
        assign F = ~A & ~B | C & ~D;
    """

    expression = expression.strip()

    if expression.startswith("F ="):
        expression = expression[3:].strip()

    if expression == "0":
        return "assign F = 1'b0;"

    if expression == "1":
        return "assign F = 1'b1;"

    terms = expression.split("+")

    verilog_terms = []

    for term in terms:
        term = term.strip()

        literals = []
        i = 0

        while i < len(term):

            variable = term[i]

            if variable in "ABCD":

                if i + 1 < len(term) and term[i + 1] == "'":
                    literals.append(f"~{variable}")
                    i += 2
                else:
                    literals.append(variable)
                    i += 1

            else:
                i += 1

        if literals:
            verilog_terms.append(" & ".join(literals))

    if not verilog_terms:
        return "assign F = 1'b0;"

    verilog_expression = " | ".join(verilog_terms)

    return f"assign F = {verilog_expression};"


def generate_verilog(expression, num_variables):
    """Generate a complete synthesizable Verilog module."""

    inputs = ", ".join(
        ["A", "B", "C", "D"][:num_variables]
    )

    assignment = expression_to_verilog(expression)

    code = f"""module kmap_solution(
    input {inputs},
    output F
);

    {assignment}

endmodule
"""

    return code