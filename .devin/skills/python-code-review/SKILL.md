---
name: python-code-review
description: Review Python source code for syntax, logic, exception handling, PEP 8, duplication, security, and performance issues
argument-hint: "[file-or-directory]"
allowed-tools:
  - read
  - grep
  - glob
permissions:
  allow:
    - Exec(python3 -m py_compile *)
    - Exec(python3 -m flake8 *)
    - Exec(python3 -m pylint *)
    - Exec(python3 -m mypy *)
    - Exec(python3 -m bandit *)
    - Exec(ruff *)
    - Exec(flake8 *)
    - Exec(pylint *)
    - Exec(bandit *)
    - Exec(black --check *)
    - Exec(mypy *)
---

Perform a structured code review of the Python source code the user specifies. If they give a file or directory, review that; otherwise review all `*.py` files in the project, excluding virtualenvs (`.venv`, `venv`), `node_modules`, and build artifacts.

Read every target file in full — do not review code out of context.

## Tooling

When available, supplement manual review with (install nothing; skip tools that aren't present):

- `python3 -m py_compile <file>` — syntax errors
- `ruff check` / `flake8` / `pylint` — PEP 8 and lint
- `bandit` — security issues
- `black --check` — formatting drift
- `mypy` — type errors

Tool output supports the review; it does not replace reading the code.

## Review Checklist

### 1. Syntax errors
- Compile each file; report the exact error message and location.

### 2. Logical errors
- Wrong operators (`=` vs `==`, `is` vs `==` on values, `and`/`or` precedence)
- Off-by-one errors and wrong loop bounds
- Mutable default arguments (`def f(x=[])`)
- Late-binding closures in loops
- Unreachable code, missing `return`, ignored return values
- Inverted or incomplete conditionals; unhandled edge cases (empty input, None, zero)
- Shadowing builtins or enclosing variables

### 3. Exception handling
- Bare `except:` or `except Exception:` that swallows errors silently
- `try` blocks far larger than the risky operation
- Missing handling for expected failures (I/O, parsing, network, type conversion)
- Exceptions raised/caught in `finally` or cleanup paths
- Raising generic `Exception` instead of a specific type; error messages that leak internals

### 4. PEP 8 compliance
- Naming: `snake_case` for functions/variables, `PascalCase` classes, `UPPER_CASE` constants
- Line length, indentation consistency, tabs vs spaces
- Import grouping/order, unused imports, wildcard imports
- Missing docstrings on public modules/classes/functions
- Blank-line conventions around top-level defs and methods

### 5. Code duplication
- Repeated blocks (~3+ lines) with identical or near-identical logic — recommend extraction
- Copy-pasted branches differing only in literals
- Parallel functions doing the same thing for different types

### 6. Security vulnerabilities
- `eval`/`exec`/`compile` on untrusted input; `os.system`; `subprocess` with `shell=True` and string interpolation
- Hardcoded secrets, passwords, tokens, API keys
- SQL built via string concatenation/formatting (injection risk)
- `pickle.loads`, `yaml.load` without `SafeLoader`, `marshal` on untrusted data
- `assert` used for input validation or authorization
- Weak crypto (`md5`, `sha1`, `random` for security purposes); disabled TLS verification
- Path traversal: unvalidated paths joined to `open()`, `send_file`, etc.
- Secrets or PII written to logs; debug mode left enabled

### 7. Performance issues
- O(n²)+ patterns: nested loops over the same data; `in`/`index` on lists inside loops (suggest `set`/`dict`)
- String concatenation in loops (suggest `''.join` or f-strings); loops that should be comprehensions
- Repeated pure computation that could be cached (`functools.lru_cache`, hoisting)
- Reading entire files into memory when streaming suffices; unnecessary copies/conversions
- Global lookups or recompilation (regex) inside hot loops

## Output Format

Report every finding as:

### [SEVERITY] Short title
- **File:** `path/to/file.py`, line N (or lines N–M)
- **Issue:** what the problem is and why it matters
- **Recommended correction:** how to fix it
- **Suggested change:**

```python
# corrected code the user can apply directly
```

### Severity levels

| Level | Meaning |
|---|---|
| **Critical** | Security vulnerability, data loss, or crash in normal use |
| **High** | Bug that produces wrong results; unhandled common error path |
| **Medium** | Real problem with a workaround; poor exception handling; meaningful perf cost |
| **Low** | PEP 8/style violations, minor duplication, micro-optimizations |

Order findings by severity (Critical first), then by file. Finish with:

1. A summary table — count of findings per severity
2. A one-line verdict: `ship` / `fix before merge` / `needs rework`

## Rules

- **Do not modify code.** Review and report only — apply fixes solely when the user explicitly asks for them.
- Cite real line numbers from the actual files; never invent findings.
- If a category is clean, say so in one line rather than manufacturing issues.
- Keep "Suggested change" snippets minimal and directly applicable.
