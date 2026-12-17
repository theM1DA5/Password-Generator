# Password Generator

A simple command-line password generator written in Python.

The program allows users to generate random passwords with a specified length. Generated passwords contain a combination of uppercase and lowercase letters, numbers, and symbols.

## Features

- Generate random passwords.
- Set a custom password length.
- Use uppercase and lowercase letters.
- Include numbers and symbols.
- Generate multiple passwords during one session.
- Exit through the interactive menu.

## Technologies

- Python 3
- `random` module
- `string` module

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

1. Download or clone the repository.
2. Open a terminal in the project directory.
3. Run the following command:

```bash
python "random password.py"
```

## How to Use

1. Select option `1` to create a password.
2. Enter the required password length.
3. The generated password will appear in the terminal.
4. Select option `2` to exit.

## Project Status

Basic implementation.

Input validation and error handling are not implemented. The program may return an error if the requested password length is invalid or exceeds the available character count.

**Security Note:** This project uses Python's `random` module. It is suitable for basic practice, but it should not be used to generate passwords for sensitive accounts. The `secrets` module is more suitable for security-related password generation.
