# My First Project

Welcome! This repository is a place to collect useful learning resources, keep practical notes, and practice the everyday workflow of maintaining a project with Git and GitHub.

## What you'll find here

- **Learning resources:** links to reliable guides for Git, GitHub, Markdown, and related tools.
- **Project notes:** short explanations and examples that are useful to revisit.
- **Contribution guide:** instructions for proposing improvements and adding resources.

## Getting started

1. Browse [the learning resources](docs/resources.md).
2. Read [CONTRIBUTING.md](CONTRIBUTING.md) before suggesting a change.
3. Open an issue to suggest a topic or report a problem.
4. Submit a pull request when you're ready to contribute.

## Project goals

- Keep information clear, practical, and beginner-friendly.
- Prefer official documentation and reputable learning materials.
- Include a short explanation of why each resource is useful.
- Review links periodically so outdated information can be corrected.

## Current status

This is an evolving personal learning project. Suggestions and improvements are welcome.

## License

No open-source license has been selected yet. Until one is added, the contents are not granted an open-source reuse license by default.

## First hands-on project: Python calculator

The repository includes a small command-line calculator in `calculator.py`. It supports addition, subtraction, multiplication, and division, and handles invalid operators and division by zero.

### Requirements

- Python 3.8 or newer
- No third-party packages are required

### Run it

From the repository folder, run:

```bash
python calculator.py
```

Enter the first number, an operator (`+`, `-`, `*`, or `/`), and the second number. Enter `q` at the operator prompt to quit.

### Run the tests

Run the automated test suite with:

```bash
python -m unittest -v
```

The tests cover all four operations, division by zero, and unsupported operators.
