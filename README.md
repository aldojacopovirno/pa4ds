# (Elements of) Programming and Algorithms for Data Science

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Exercises](https://img.shields.io/badge/Exercises-171%20Total-f39c12?logo=codeforces&logoColor=white)](https://github.com/aldojacopovirno/pa4ds)
[![Focus: Algorithms](https://img.shields.io/badge/Focus-Algorithms-6f42c1)](https://github.com/topics/algorithms)
[![Focus: Data Science](https://img.shields.io/badge/Focus-Data%20Science-4c8c4a)](https://github.com/topics/data-science)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](https://github.com/aldojacopovirno/pa4ds/pulls)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

This repository is designed as an approachable, hands-on practice space for the Python building blocks used in data science (and general programming). The aim is to provide a (beginner-friendly) collection of bite-sized exercises that can be solved with a few lines of code, illustrating clear, readable, and intuitive problem-solving patterns.

## Repository Structure

```text
pa4ds/
├── arithmetic/       
├── binary_files/
├── bitwise_operations/
├── conditionals/     
├── dictionaries/     
├── exceptions/
├── functions/        
├── games/            
├── inheritance/
├── iterators_generators/
├── lists/            
├── loops/
├── mixed_practice/
├── object_orientation/
├── operator_overloading/
├── randomness/
├── recursion/
├── sorting/
├── strings/          
├── text_files/
├── tuples/           
├── .gitignore
├── CONVENTIONS.md
├── LICENSE
├── requirements.txt
└── README.md
```

## Topics & Exercises

These exercises are strictly for educational purposes and are not intended for production environments. Solutions prioritize clarity, readability, and step-by-step logic over premature optimization (which is outside the scope of this repository).

Exercises within each topic folder progress from trivial one-liners to "more complex" problems that require multiple steps and (deeper) reasoning. Each exercise is self-contained in a single `.py` file, with the assignment described in comments at the top. The `text_files/`, `binary_files/` and `mixed_practice/` exercises also use small auxiliary `.txt` files stored beside them; files they generate (`*.tmp`, `letter_fractions.csv`, `encrypted.txt`, `contacts.txt`) are git-ignored.

| Topic | Exercises | Core Concepts & Highlights |
| :--- | :---: | :--- |
| [`arithmetic/`](arithmetic/) | **9** | Calculations, numeric representations, and units |
| [`binary_files/`](binary_files/) | **4** | Byte-level reading and writing, simple encryption, half-byte compression |
| [`bitwise_operations/`](bitwise_operations/) | **7** | Binary strings, bit masks, shifts, xor encryption, boolean flags |
| [`conditionals/`](conditionals/) | **3** | Branching logic, decisions, and boundary cases |
| [`dictionaries/`](dictionaries/) | **5** | Key-value mappings, frequency counts, lookups, and aggregations |
| [`exceptions/`](exceptions/) | **1** | Handling errors with `try` and `except`, one message per error type |
| [`functions/`](functions/) | **18** | Reusable calculations, scope, and input helper wrappers |
| [`games/`](games/) | **2** | Interactive mini-games built with simple data structures |
| [`inheritance/`](inheritance/) | **2** | Subclasses, `super()`, abstract base classes, and polymorphism |
| [`iterators_generators/`](iterators_generators/) | **4** | Iterator classes, `StopIteration`, `zip`, generator expressions, and `yield` |
| [`lists/`](lists/) | **10** | Sequence operations, slicing, and search algorithms |
| [`loops/`](loops/) | **11** | Iterative algorithms, accumulators, and repetition patterns |
| [`mixed_practice/`](mixed_practice/) | **34** | Longer problems that combine several topics: input validation, menus, recursion, sorting, files, sets, matrices, and classes |
| [`object_orientation/`](object_orientation/) | **10** | Classes, attributes, methods, composition, validated properties, and rectangle overlap |
| [`operator_overloading/`](operator_overloading/) | **9** | Special methods for comparisons, arithmetic, and container behavior in custom classes |
| [`randomness/`](randomness/) | **3** | Pseudo-random values, dice simulations, and shuffling |
| [`recursion/`](recursion/) | **11** | Numeric and list base cases, Fibonacci, palindromes, call tracing, trees, subset search |
| [`sorting/`](sorting/) | **3** | Selection and merge sort, binary search on sorted data |
| [`strings/`](strings/) | **9** | Character traversal, pattern checking, and text transformations |
| [`text_files/`](text_files/) | **11** | Reading and writing files, line-by-line processing, word and letter counts, CSV output |
| [`tuples/`](tuples/) | **5** | Immutable records, unpacking, and sequence comparisons |

## Getting Started

### Prerequisites

- **[Python 3.9+](https://www.python.org/downloads/)** (or higher)
- **[Git](https://git-scm.com/downloads)**

### Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aldojacopovirno/pa4ds.git
   cd pa4ds
   ```

2. **(Recommended) Create and activate a virtual environment:**
   - On **macOS / Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - On **Windows**:
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```

3. **Install dependencies:**
   Most exercises rely exclusively on Python's standard library. Check `requirements.txt` for optional dependencies:
   ```bash
   pip install -r requirements.txt
   ```

> [!NOTE]
> `functions/01_try_pcinput.py` requires the external `pcinput` helper module. It is not included in this repository and must be provided separately if you run that specific exercise.

### Running an Exercise

Run any exercise script directly using Python from the repository root:

```bash
python3 arithmetic/01_seconds_in_a_week.py
```

`mixed_practice/30_word_frequency_analysis.py` also needs the path of a text file as a command-line argument:

```bash
python3 mixed_practice/30_word_frequency_analysis.py text_files/rose_speech.txt
```

> [!TIP]
> Interactive exercises prompt for input in the terminal: make sure to run them in an active terminal session.

## Conventions

See [CONVENTIONS.md](CONVENTIONS.md) for shared mathematical notation, naming conventions (`snake_case`, `UPPER_SNAKE_CASE`), and coding standards followed across all solutions.

## Contributing

All code solutions proposed are intended as educational examples. Given that there are many ways to approach each problem, the solutions provided are not the only correct ones. There are plenty of ways to solve the exercises, and the solutions here are not necessarily the most efficient or elegant. Nevertheless, the goal is to provide a clear and understandable approach to each problem. If you find a better solution, feel free to fork the repository and submit a pull request!

## License

This repository is a personal project and is in no way affiliated with any educational institution or organization. Any resemblance to external materials is purely coincidental.

Original code and documentation in this collection are licensed under the **MIT License**; see [LICENSE](LICENSE). External modules and materials not owned by the author are excluded and remain under their respective terms.
