import argparse
DEAD = "q_dead"
def build_prefix_dfa(prefix, alphabet):
   
    alphabet = list(dict.fromkeys(alphabet))

    if not alphabet:
        raise ValueError("Alphabet cannot be empty.")

    # Validate prefix
    for symbol in prefix:
        if symbol not in alphabet:
            raise ValueError(
                f"Prefix symbol '{symbol}' is not in the alphabet."
            )

    n = len(prefix)
    states = [f"q{i}" for i in range(n + 1)]
    states.append(DEAD)
    labels = {
        f"q{i}": prefix[:i]
        for i in range(n + 1)
    }
    state_of_string = {
        value: state
        for state, value in labels.items()
    }

    start = "q0"
    final = f"q{n}"

    delta = {}
    for i in range(n):
        current_state = f"q{i}"

        for symbol in alphabet:
            combined = labels[current_state] + symbol

            next_state = state_of_string.get(combined, DEAD)

            delta[(current_state, symbol)] = next_state
    for symbol in alphabet:
        delta[(final, symbol)] = final
    for symbol in alphabet:
        delta[(DEAD, symbol)] = DEAD

    return {
        "states": states,
        "alphabet": alphabet,
        "delta": delta,
        "start": start,
        "accepting": {final},
        "labels": labels
    }
def validate_string(dfa, string):
    for symbol in string:
        if symbol not in dfa["alphabet"]:
            raise ValueError(
                f"Invalid input symbol: '{symbol}'"
            )
def trace(dfa, string):
    validate_string(dfa, string)
    current_state = dfa["start"]
    path = [current_state]

    for symbol in string:
        current_state = dfa["delta"][(current_state, symbol)]
        path.append(current_state)
    return path
def accepts(dfa, string):

    path = trace(dfa, string)
    final_state = path[-1]

    return final_state in dfa["accepting"]


def format_table(dfa):
    
    header = ["State", "Acceptance"] + dfa["alphabet"]
    rows = []

    for state in dfa["states"]:

        acceptance = dfa["labels"].get(state, "DEAD")

        if acceptance == "":
            acceptance = "Λ"

        marker = ""

        if state == dfa["start"]:
            marker += "→"

        if state in dfa["accepting"]:
            marker += "*"

        row = [
            marker + state,
            acceptance
        ]

        for symbol in dfa["alphabet"]:
            row.append(dfa["delta"][(state, symbol)])

        rows.append(row)

    widths = [
        max(len(str(row[i])) for row in [header] + rows)
        for i in range(len(header))
    ]

    def format_row(row):
        return "  ".join(
            str(value).ljust(width)
            for value, width in zip(row, widths)
        )

    separator = "-" * (
        sum(widths) + 2 * (len(widths) - 1)
    )

    result = [format_row(header), separator]

    for row in rows:
        result.append(format_row(row))

    return "\n".join(result)


def print_table(dfa):
    print("\nDFA Transition Table")
    print("=" * 40)
    print(format_table(dfa))


def main():

    parser = argparse.ArgumentParser(
        description="DFA Prefix String Recognizer"
    )

    parser.add_argument(
        "prefix",
        help="Required prefix"
    )

    parser.add_argument(
        "--alphabet",
        default=None,
        help="Input alphabet, for example: ab"
    )

    parser.add_argument(
        "--test",
        nargs="*",
        default=[],
        help="Input strings to test"
    )

    args = parser.parse_args()
    if args.alphabet is not None:
        alphabet = list(args.alphabet)
    else:
        alphabet = sorted(set(args.prefix)) or ["a"]
    dfa = build_prefix_dfa(args.prefix, alphabet)

    print("\nDFA Prefix Recognizer")
    print("=" * 40)

    print("Required Prefix:", repr(args.prefix))
    print("Alphabet:", dfa["alphabet"])
    print("Start State:", dfa["start"])
    print("Accepting State:", dfa["accepting"])
    print_table(dfa)
    if args.test:

        print("\nTest Results")
        print("=" * 40)

        for string in args.test:

            try:
                path = trace(dfa, string)
                result = (
                    "ACCEPTED"
                    if path[-1] in dfa["accepting"]
                    else "REJECTED"
                )

                print(f"\nInput: {string!r}")
                print("Path:", " -> ".join(path))
                print("Result:", result)

            except ValueError as error:
                print(f"\nInput: {string!r}")
                print("Error:", error)


if __name__ == "__main__":
    main()
