# Prefix-Based Deterministic Finite Automaton (DFA)

## 1. Project Overview

This project implements a **Deterministic Finite Automaton (DFA)** that accepts strings starting with a specific prefix.

The implementation is based on the idea of constructing a DFA using a given alphabet and prefix.

## 2. Project Idea

The main idea is to check whether an input string starts with a predefined prefix.

For example:

- Alphabet: `{a, b}`
- Prefix: `aba`

The DFA accepts any string that starts with `aba`, such as:

- `aba`
- `abab`
- `ababb`
- `abaab`

It rejects strings that do not start with the required prefix, such as:

- `a`
- `abb`
- `aabba`
- `baba`

## 3. DFA Structure

The automaton consists of:

- **Initial State (q0):** The starting state.
- **Intermediate States (q1, q2):** Represent the matched prefix characters.
- **Final State (q3):** Reached when the complete prefix is matched.
- **Dead State (q_dead):** Reached when a mismatch occurs before completing the prefix.

Once the DFA reaches the final state, it accepts all remaining input symbols.

## 4. Transition Table

| State | a | b |
|---|---|---|
| → q0 | q1 | q_dead |
| q1 | q_dead | q2 |
| q2 | q3 | q_dead |
| * q3 | q3 | q3 |
| q_dead | q_dead | q_dead |

## 5. How to Run

1. Make sure Python is installed.
2. Save the code in a file named `prefix_dfa.py`.
3. Open the terminal in the project directory.
4. Run:

```bash
python prefix_dfa.py
```

## 6. Test Cases

| Input String | Expected Result |
|---|---|
| `aba` | Accepted |
| `abab` | Accepted |
| `ababb` | Accepted |
| `aabba` | Rejected |
| `abb` | Rejected |
| `baba` | Rejected |

## 7. Expected Output

```text
Input: ababb
Result: Accepted

Input: aabba
Result: Rejected
```

## 8. Key Features

- Builds a DFA based on a given prefix and alphabet.
- Generates the transition table.
- Simulates input strings.
- Uses a dead state to handle invalid prefix sequences.
- Accepts any string that starts with the required prefix.

## 9. Technologies Used

- Python 3
- Deterministic Finite Automata (DFA)
- Automata Theory

## 10. Conclusion

This project demonstrates how a Deterministic Finite Automaton can be constructed to recognize strings that begin with a specific prefix. It provides a practical implementation of the prefix-based DFA algorithm.
