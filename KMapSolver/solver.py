from itertools import combinations

VARIABLES = ["A", "B", "C", "D"]


def minterm_to_bits(minterm, num_variables):
    return format(minterm, f"0{num_variables}b")


def combine_terms(term1, term2):
    differences = 0
    result = []

    for bit1, bit2 in zip(term1, term2):
        if bit1 == bit2:
            result.append(bit1)
        else:
            differences += 1
            result.append("-")

    if differences == 1:
        return "".join(result)

    return None


def get_literals(term):
    return sum(1 for bit in term if bit != "-")


def term_to_expression(term):
    expression = ""

    for index, bit in enumerate(term):
        if bit == "1":
            expression += VARIABLES[index]
        elif bit == "0":
            expression += VARIABLES[index] + "'"

    if expression == "":
        return "1"

    return expression


def find_prime_implicants(minterms, dont_cares, num_variables):
    all_terms = sorted(set(minterms) | set(dont_cares))

    current = {}

    for minterm in all_terms:
        bits = minterm_to_bits(minterm, num_variables)
        current[bits] = {minterm}

    prime_implicants = set()

    while current:
        used = set()
        next_terms = {}
        terms = list(current.keys())

        for i in range(len(terms)):
            for j in range(i + 1, len(terms)):

                term1 = terms[i]
                term2 = terms[j]

                combined = combine_terms(term1, term2)

                if combined is not None:
                    used.add(term1)
                    used.add(term2)

                    covered = current[term1] | current[term2]

                    if combined not in next_terms:
                        next_terms[combined] = covered
                    else:
                        next_terms[combined] |= covered

        for term in terms:
            if term not in used:
                prime_implicants.add(term)

        current = next_terms

    return prime_implicants


def find_minimum_cover(prime_implicants, minterms, num_variables):

    if not minterms:
        return []

    coverage = {}

    for prime in prime_implicants:

        covered = set()

        for minterm in minterms:

            bits = minterm_to_bits(
                minterm,
                num_variables
            )

            matches = True

            for p, b in zip(prime, bits):

                if p != "-" and p != b:
                    matches = False
                    break

            if matches:
                covered.add(minterm)

        coverage[prime] = covered

    useful_primes = [
        prime
        for prime in prime_implicants
        if coverage[prime]
    ]

    best_solution = None

    for size in range(1, len(useful_primes) + 1):

        for combination in combinations(
            useful_primes,
            size
        ):

            covered = set()

            for prime in combination:
                covered |= coverage[prime]

            if covered >= set(minterms):

                literal_count = sum(
                    get_literals(prime)
                    for prime in combination
                )

                score = (
                    len(combination),
                    literal_count
                )

                if (
                    best_solution is None
                    or score < best_solution[0]
                ):
                    best_solution = (
                        score,
                        combination
                    )

        if best_solution is not None:
            break

    if best_solution is None:
        return []

    return list(best_solution[1])


def get_group_minterms(
    group_term,
    minterms,
    num_variables
):

    covered = []

    for minterm in minterms:

        bits = minterm_to_bits(
            minterm,
            num_variables
        )

        matches = True

        for p, b in zip(group_term, bits):

            if p != "-" and p != b:
                matches = False
                break

        if matches:
            covered.append(minterm)

    return covered


def solve_kmap(
    minterms,
    dont_cares,
    num_variables
):

    minterms = sorted(set(minterms))
    dont_cares = sorted(set(dont_cares))

    if not minterms:
        return "F = 0", []

    max_minterm = (2 ** num_variables) - 1

    if set(minterms) == set(
        range(max_minterm + 1)
    ):
        return (
            "F = 1",
            [{
                "term": "-" * num_variables,
                "expression": "1",
                "covered_minterms": minterms
            }]
        )

    primes = find_prime_implicants(
        minterms,
        dont_cares,
        num_variables
    )

    solution = find_minimum_cover(
        primes,
        minterms,
        num_variables
    )

    if not solution:
        return "F = 0", []

    group_details = []
    expressions = []

    for term in solution:

        expression = term_to_expression(term)

        covered = get_group_minterms(
            term,
            minterms,
            num_variables
        )

        group_details.append({
            "term": term,
            "expression": expression,
            "covered_minterms": covered
        })

        expressions.append(expression)

    final_expression = " + ".join(expressions)

    return (
        f"F = {final_expression}",
        group_details
    )