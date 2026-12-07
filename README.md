# Python Learning Portfolio

> A structured collection of Python exercises covering the fundamentals, standard library, data processing, regular expressions, testing, object-oriented programming, APIs, AI integrations, and practical mini-projects.

This repository contains **253 Python examples**, organized as small, focused scripts that demonstrate one concept at a time. It began as a CS50-style practice workspace and has grown into a broad hands-on reference for learning Python from beginner concepts to more advanced application development.

---

## What This Repository Demonstrates

By working through this collection, the learner practices:

- Writing and running Python programs
- Accepting and validating user input
- Working with strings, numbers, lists, dictionaries, sets, and tuples
- Building reusable functions and managing program entry points
- Using loops, Boolean logic, comparisons, and pattern matching
- Handling exceptions and predictable error paths
- Reading and writing text, CSV, and binary files
- Using modules, packages, command-line arguments, and virtual environments
- Parsing and transforming structured data
- Applying regular expressions to real-world text
- Writing unit tests with `pytest`
- Designing classes, properties, inheritance, and class/instance behavior
- Using generators, comprehensions, `map`, `filter`, `*args`, `**kwargs`, and unpacking
- Calling HTTP and third-party APIs
- Building and manipulating images
- Exploring modern AI APIs and generated media workflows

---

## Repository Map

| Area | Python concept | Folder |
|---|---|---|
| First steps | `print`, variables, comments, input, arithmetic, string formatting | [BasicInputOutput/](./BasicInputOutput/) |
| Functions | Definitions, parameters, return values, defaults, `main()` | [functions/](./functions/) |
| Conditions | `if`, `elif`, `else`, Boolean operators, parity, `match` | [conditions/](./conditions/) |
| Loops | `for`, `while`, `break`, `continue`, nested loops, ranges | [loop/](./loop/) |
| Lists | Iteration, indexing, length, list manipulation | [lists/](./lists/) |
| Dictionaries | Key-value data, nested dictionaries, iteration, lookup patterns | [dictionary/](./dictionary/) |
| Exceptions | `try`, `except`, `else`, `finally`, `pass`, custom validation loops | [exceptions/](./exceptions/) |
| Libraries | `random`, `statistics`, `sys`, command-line arguments, slicing | [libraries/](./libraries/) |
| Packages | Importing and using third-party packages such as `cowsay` | [packages/](./packages/) |
| File I/O | Opening, appending, reading, sorting, and formatting file content | [FileIO/](./FileIO/) |
| CSV | `csv.reader`, `DictReader`, `DictWriter`, sorting, and data export | [CSV/](./CSV/) |
| Regular expressions | Search, substitution, groups, anchors, character classes | [regularExpressions/](./regularExpressions/) |
| Case and text matching | Case-insensitive matching, capture groups, name and URL parsing | [caseSensitivity/](./caseSensitivity/) |
| User text processing | URL parsing, username extraction, prefix/removal, text substitution | [userInput/](./userInput/) |
| Unit testing | Assertions, expected exceptions, parameter behavior, `pytest` | [UnitTests/](./UnitTests/) |
| Object-oriented programming | Classes, constructors, properties, validation, inheritance, operators | [OOPsProgramming/](./OOPsProgramming/) |
| Advanced Python | Generators, comprehensions, `enumerate`, `map`, `filter`, decorators, unpacking | [EtCetera/](./EtCetera/) |
| APIs | HTTP requests, JSON responses, command-line API queries | [APIs/](./APIs/) |
| Image/media | Animated GIF construction and QR-code output | [binaryFiles/](./binaryFiles/) and [QRCode.py](./QRCode.py) |
| AI experiments | Google GenAI SDK, Gemini content generation, code execution, and media workflows | [GeminiOmniFlash/](./GeminiOmniFlash/) |

---

## Learning Journey

### 1. Core input and output

Start with [BasicInputOutput/](./BasicInputOutput/). These examples introduce `print()`, `input()`, variables, concatenation, integer and float arithmetic, rounding, comments, whitespace removal, title casing, and formatted strings.

Representative files include:

- [hello.py](./BasicInputOutput/hello.py) - the first Python program
- [input.py](./BasicInputOutput/input.py) - reading interactive input
- [IntCalculation.py](./BasicInputOutput/IntCalculation.py) - integer arithmetic
- [roundTwoDecimalPlaces.py](./BasicInputOutput/roundTwoDecimalPlaces.py) - rounding and presentation
- [formattingString.py](./BasicInputOutput/formattingString.py) - f-string formatting

### 2. Control flow and reusable code

Move through [conditions/](./conditions/), [loop/](./loop/), and [functions/](./functions/) to learn how Python makes decisions and repeats work.

You will see:

- `if`, `elif`, `else`, `and`, `or`, and structural pattern matching
- `for` and `while` loops
- Nested loops for rows and columns
- Functions with parameters and return values
- Default arguments and `main()` entry points
- Code that keeps asking for valid input until the user provides it

### 3. Data structures

The [lists/](./lists/) and [dictionary/](./dictionary/) folders show how to represent, iterate over, and transform collections. The Mario examples combine nested loops and print patterns with collection-oriented data.

The CSV section develops these skills further by reading tabular data, converting rows into dictionaries/lists, sorting records, splitting values, and writing new CSV files.

### 4. Files, errors, and the standard library

[FileIO/](./FileIO/) demonstrates text-file reads and appends, including `with`-based resource management. [exceptions/](./exceptions/) teaches safe conversion and handling of invalid input instead of allowing programs to fail unexpectedly.

The [libraries/](./libraries/) folder covers modules such as `random`, `statistics`, and `sys`. It also introduces command-line arguments and list slicing.

### 5. Text transformation and patterns

[regularExpressions/](./regularExpressions/) and [caseSensitivity/](./caseSensitivity/) apply `re` for email validation, name formatting, search, substitution, capture groups, and case-insensitive matching.

[userInput/](./userInput/) contains practical parsing examples, including Twitter/X-style URLs and prefixes.

### 6. Testing

[UnitTests/](./UnitTests/) demonstrates a clear test-driven approach:

- A small function such as `square()` is separated from interactive input.
- Tests check positive, negative, and zero values.
- `pytest.raises` verifies that invalid input raises the expected exception.
- Assertions define and protect the behavior of the implementation.

Run the tests with:

```powershell
python -m pytest UnitTests
```

### 7. Object-oriented programming

[OOPsProgramming/](./OOPsProgramming/) progresses from simple student objects to validated classes and inheritance.

Important concepts include:

- Classes and `__init__`
- Instance attributes and methods
- `@property` getters and setters
- `__str__` for human-readable object output
- `raise` and custom validation
- Class methods and class variables
- Inheritance and `super()`
- Operator/decorator experiments
- Immutable tuple-based patterns

Notable examples:

- [OOPClass01.py](./OOPsProgramming/OOPClass01.py) - creating a simple object
- [decorators01.py](./OOPsProgramming/decorators01.py) - properties and validation
- [ClassMethods01.py](./OOPsProgramming/ClassMethods01.py) - class-level state
- [wizard.py](./OOPsProgramming/wizard.py) - inheritance across `Wizard`, `Student`, and `Professor`

### 8. Advanced Python constructs

[EtCetera/](./EtCetera/) is the advanced practice area. It includes:

- `enumerate` and more expressive list operations
- `map`, `filter`, and `lambda`
- List and dictionary unpacking
- `*args` and `**kwargs`
- Generator functions and lazy-style iteration
- Sets and duplicate removal
- Global variables and the `global` keyword
- Docstrings
- `argparse`
- Constants and class state
- Variable and balance manipulation

---

## Showcase and Integration Projects

### API usage

The [APIs/](./APIs/) folder demonstrates calling external services. [appleApi.py](./APIs/appleApi.py) sends a search request to the iTunes Search API, passes command-line input into the query, and prints the JSON response.

It is useful practice for:

- `requests`
- URL construction
- Command-line arguments
- JSON parsing
- Small service integrations

### QR-code generation

[QRCode.py](./QRCode.py) generates both PNG and SVG QR codes with `pyqrcode`. The repository also includes [myqr.png](./myqr.png) and [myqr.svg](./myqr.svg) as generated examples.

### Animated GIF creation

[binaryFiles/costumes.py](./binaryFiles/costumes.py) uses Pillow and command-line image paths to combine two frames into an animated GIF. The `costume1.gif`, `costume2.gif`, and `costumes.gif` files are accompanying image assets.

### AI and Google Gemini experiments

[GeminiOmniFlash/](./GeminiOmniFlash/) contains experiments using Google GenAI SDK integrations. Some examples cover:

- Streaming generated content
- Configurable thinking levels
- Built-in code execution
- Graph cycle detection and prime-number calculations
- Text-to-video interactions
- Image and text generation

The Gemini examples load `GEMINI_API_KEY` from the environment or a local `.env` file. To configure them, copy [GeminiOmniFlash/.env.example](./GeminiOmniFlash/.env.example) to `GeminiOmniFlash/.env` and add your key there. Local `.env` files are ignored by Git; never commit credentials or generated secrets.

---

## Project Structure

```text
CS50_Python/
├── BasicInputOutput/       Foundations: print, input, variables, formatting
├── functions/              Functions and main entry points
├── conditions/             Comparisons and conditional logic
├── loop/                   For and while loops
├── lists/                  List operations
├── dictionary/             Dictionary and nested structure exercises
├── exceptions/             Robust input and exception handling
├── libraries/              Standard-library modules
├── packages/               Third-party package usage
├── FileIO/                 Text file operations
├── CSV/                    CSV reading, sorting, and writing
├── regularExpressions/     Regex validation and transformation
├── caseSensitivity/        Case-insensitive regex and capture groups
├── userInput/              URL and username parsing
├── UnitTests/              pytest and assertion examples
├── OOPsProgramming/        Classes and object-oriented design
├── EtCetera/               Advanced Python language features
├── APIs/                   HTTP APIs and JSON
├── binaryFiles/            Image/GIF processing
├── GeminiOmniFlash/        Google GenAI SDK experiments
├── QRCode.py               QR-code generator
├── myqr.png                Generated PNG example
└── myqr.svg                Generated SVG example
```

The `.venv/`, cache folders, and generated Python bytecode are local development artifacts and are not part of the learning material.

---

## Running the Examples

This repository is written for Windows and Python. Use an isolated virtual environment where possible.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Install only the dependencies needed for the example you want to run. Common packages in this workspace include:

```powershell
python -m pip install pytest requests pillow cowsay pyqrcode pypng python-dotenv google-genai
```

Run a standalone script from the repository root:

```powershell
python .\BasicInputOutput\hello.py
python .\UnitTests\calculator.py
python .\OOPsProgramming\wizard.py
```

Some scripts intentionally demonstrate command-line arguments. For example:

```powershell
python .\libraries\pythonsys03.py Alice
python .\APIs\appleApi.py Weezer
python .\packages\cowsay01.py Alice
```

Relative file paths used by CSV and File I/O examples may require running those scripts from their respective folder.

---

## Suggested Learning Path

1. [BasicInputOutput/](./BasicInputOutput/)
2. [functions/](./functions/)
3. [conditions/](./conditions/)
4. [loop/](./loop/)
5. [lists/](./lists/) and [dictionary/](./dictionary/)
6. [exceptions/](./exceptions/)
7. [libraries/](./libraries/)
8. [FileIO/](./FileIO/) and [CSV/](./CSV/)
9. [regularExpressions/](./regularExpressions/)
10. [UnitTests/](./UnitTests/)
11. [OOPsProgramming/](./OOPsProgramming/)
12. [EtCetera/](./EtCetera/)
13. [APIs/](./APIs/), [QRCode.py](./QRCode.py), [binaryFiles/](./binaryFiles/), and [GeminiOmniFlash/](./GeminiOmniFlash/)

---

## How to Use These Examples

- Read the filename and source together; most files are intentionally small.
- Run the script before changing it.
- Change one input or one expression and predict the result.
- Refactor repeated code into functions.
- Add tests for edge cases and invalid input.
- Progress from script-style code to a `main()` function and then to classes.
- Keep API credentials outside source control.

## Repository Status

This is an evolving practice portfolio: some files show multiple solutions to the same problem, and some AI/API examples depend on SDK versions or external services. The value of the repository is the visible progression from simple syntax to increasingly modular, testable, and integrated Python code.
