# My First Project

A beginner-friendly Python project for learning programming, testing, and GitHub workflows. The repository currently includes a command-line calculator, automated unit tests, and a small collection of learning resources.

## Project features

- Addition, subtraction, multiplication, and division
- Floor division, modulo, and exponentiation
- Input validation and helpful error messages
- Protection against division by zero and unsupported numeric results
- Automated tests using Python's built-in `unittest` framework
- GitHub Actions workflow that runs the tests automatically

## Requirements

- Python 3.10 or newer
- No third-party Python packages are required

## Run the calculator

Clone the repository and open a terminal in the project folder:

```bash
git clone https://github.com/BobMan60/my-first-project.git
cd my-first-project
python calculator.py
```

On some Windows installations, use `py calculator.py` if the `python` command is not available.

### Supported operations

| Operator | Operation | Example |
|---|---|---|
| `+` | Addition | `8 + 2 = 10` |
| `-` | Subtraction | `8 - 2 = 6` |
| `*` | Multiplication | `8 * 2 = 16` |
| `/` | Division | `8 / 2 = 4` |
| `//` | Floor division | `9 // 2 = 4` |
| `%` | Remainder (modulo) | `9 % 2 = 1` |
| `**` | Exponentiation | `2 ** 3 = 8` |

Enter `q` when asked for the first number to quit. The calculator uses real numbers; calculations that would produce complex or non-finite results are rejected with a clear message.

## Run the tests

Run the full test suite from the project folder:

```bash
python -m unittest discover -v
```

The tests cover each operation, decimal arithmetic, invalid input, non-finite values, division by zero, and overflow.

## Project structure

```text
my-first-project/
├── .github/
│   └── workflows/
│       └── tests.yml
├── docs/
│   ├── calculator-guide.md
│   └── resources.md
├── .gitignore
├── calculator.py
├── test_calculator.py
├── CONTRIBUTING.md
└── README.md
```

## Automatic testing

GitHub Actions runs the unit tests when code is pushed to `main` or when a pull request targets `main`. You can see the results in the repository's **Actions** tab.

## Learning resources

- [Git documentation](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com/)
- [GitHub Skills](https://skills.github.com/)
- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Python unittest documentation](https://docs.python.org/3/library/unittest.html)

See [docs/resources.md](docs/resources.md) for more learning links and [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Project goals

This is a learning project. Changes should be useful, understandable, tested, and documented. See [CONTRIBUTING.md](CONTRIBUTING.md) before proposing improvements.

## License

No open-source license has been selected. Until a license is added, the repository contents are not granted an open-source reuse license by default.
