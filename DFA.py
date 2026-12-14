
def build_prefix_dfa(prefix, alphabet):

    # Remove duplicate symbols
    alphabet = list(dict.fromkeys(alphabet))

    if not alphabet:
        raise ValueError("Alphabet cannot be empty.")

    # Validate prefix
    for symbol in prefix:
        if symbol not in alphabet:
            raise ValueError(f"Invalid symbol: {symbol}")

    n = len(prefix)

    # Create states
    states = [f"q{i}" for i in range(n + 1)]
    dead_state = "q_dead"
    states.append(dead_state)

    initial_state = "q0"
    final_state = f"q{n}"

    # Build transition table
    transitions = {}

    for i in range(n + 1):
        current_state = f"q{i}"
        transitions[current_state] = {}

        for symbol in alphabet:

            if i == n:
                # Prefix is completely matched
                transitions[current_state][symbol] = final_state

            elif symbol == prefix[i]:
                # Correct next prefix character
                transitions[current_state][symbol] = f"q{i+1}"

            else:
                # Incorrect prefix character
                transitions[current_state][symbol] = dead_state

    # Dead state transitions
    transitions[dead_state] = {}

    for symbol in alphabet:
        transitions[dead_state][symbol] = dead_state

    return states, transitions, initial_state, final_state


def print_transition_table(states, transitions, alphabet):

    print("\n========== DFA TRANSITION TABLE ==========")

    print("State".ljust(15), end="")

    for symbol in alphabet:
        print(symbol.ljust(12), end="")

    print("\n" + "-" * (15 + 12 * len(alphabet)))

    for state in states:

        marker = ""

        if state == "q0":
            marker = "-> "

        if state == states[-2]:
            marker = "* "

        print((marker + state).ljust(15), end="")

        for symbol in alphabet:
            print(transitions[state][symbol].ljust(12), end="")

        print()


def test_string(string, alphabet, transitions,
                initial_state, final_state):

    current_state = initial_state

    print("\n========== DFA EXECUTION ==========")
    print("Input:", string)
    print("Starting State:", current_state)

    for symbol in string:

        if symbol not in alphabet:
            print("Invalid input symbol:", symbol)
            return False

        next_state = transitions[current_state][symbol]

        print(f"Read '{symbol}': {current_state} -> {next_state}")

        current_state = next_state

    print("Final State:", current_state)

    if current_state == final_state:
        print("Result: ACCEPTED")
        return True
    else:
        print("Result: REJECTED")
        return False


# ================= MAIN PROGRAM =================

alphabet = ['a', 'b']
prefix = "aba"

states, transitions, initial_state, final_state = \
    build_prefix_dfa(prefix, alphabet)

print("Alphabet:", alphabet)
print("Required Prefix:", prefix)

print_transition_table(states, transitions, alphabet)

# Test examples
test_string("ababb", alphabet, transitions,
            initial_state, final_state)

test_string("aabba", alphabet, transitions,
            initial_state, final_state)
