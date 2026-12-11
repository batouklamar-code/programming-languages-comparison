# One Program, Five Languages 🧩

The same small program written in **Python, Haskell, Prolog, Rust and Scheme**, to compare how different programming paradigms solve the same problem. There is also a **quantum "hello world"** written with Qiskit.

Course project for **Programming Languages (CS3713)** at Umm Al-Qura University (Fall 2026).

## The program: Student Pass Checker

Each version stores four students (HANA 85, SARA 42, NOOR 73, LINA 48) and returns the names of those who scored **50 or higher**: `HANA` and `NOOR`.

| Language | Paradigm | File | How it filters |
|---|---|---|---|
| **Python** | Multi-paradigm (imperative, OOP, functional) | [`python/passed.py`](python/passed.py) | List comprehension |
| **Haskell** | Purely functional, lazy | [`haskell/Passed.hs`](haskell/Passed.hs) | List comprehension with types |
| **Prolog** | Logic / declarative | [`prolog/passed.pl`](prolog/passed.pl) | A rule, then `findall` collects every answer |
| **Rust** | Systems language (imperative + functional) | [`rust/main.rs`](rust/main.rs) | `filter` and `map` on an iterator |
| **Scheme** | Functional, minimal core (Lisp family) | [`scheme/passed.scm`](scheme/passed.scm) | `filter` with a `lambda` |

The same idea in two very different styles:

```python
# Python: say HOW to build the list
[name for name, score in records.items() if score >= 50]
```

```prolog
% Prolog: state WHAT is true and let the engine search
passed(Name) :- student(Name, Score), Score >= 50.
```

## What makes each language different

| Language | Typing | Memory | Unique point |
|---|---|---|---|
| Python | Dynamic, strong | Garbage collected | Indentation is part of the syntax |
| Haskell | Static, inferred | Garbage collected | No side effects; values computed only when needed |
| Prolog | Dynamic | Garbage collected | No written control flow: the engine backtracks |
| Rust | Static, inferred | **Ownership and borrowing**, no garbage collector | Memory safety checked at compile time |
| Scheme | Dynamic | Garbage collected | Code and data are both lists |

## Quantum hello world

[`quantum/hello_quantum.py`](quantum/hello_quantum.py) builds a **Bell state** with Qiskit: a Hadamard gate puts qubit 0 in superposition, a CNOT gate entangles qubit 1 with it, and both are measured 1,024 times.

```
{'11': 534, '00': 490}
```

You only ever get `00` or `11`, never `01` or `10`. The two qubits always agree: that's entanglement.

The project also discusses how quantum languages differ from classical ones: qubits can't be copied (no-cloning), measurement is random and changes the state, and errors are handled with error correction instead of exceptions.

## Run it

| Language | Command |
|---|---|
| Python | `python3 python/passed.py` |
| Haskell | `runghc haskell/Passed.hs` |
| Prolog | `swipl prolog/passed.pl`, then `?- findall(N, passed(N), L).` |
| Rust | `rustc rust/main.rs -o passed && ./passed` |
| Scheme | `racket scheme/passed.scm` or `guile scheme/passed.scm` |
| Quantum | `pip install qiskit` then `python3 quantum/hello_quantum.py` |

## What I learned

How imperative, functional and logic languages solve the same problem differently; the difference between syntax and semantics; static versus dynamic typing; garbage collection versus Rust's ownership; and the basics of quantum programming.
