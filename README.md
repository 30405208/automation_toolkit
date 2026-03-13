<!-- Readme Boilerplate 1.1.0 -->
<!-- Readme is not complete and checked! -->
<!-- Badges are not set up!-->
<!-- Python version unknown. (Use vermin .) -->

<!-- Search this document for "update" -->

# Automation Toolkit

<!-- Optional: Add project badges here -->

<!-- GitHub Project Badges (uncomment to use) -->
<!-- [![Build Status](https://github.com/username/repo/workflows/CI/badge.svg)](https://github.com/username/repo/actions) -->
<!-- [![Coverage Status](https://coveralls.io/repos/github/username/repo/badge.svg?branch=main)](https://coveralls.io/github/username/repo?branch=main) -->
<!-- [![GitHub release](https://img.shields.io/github/v/release/username/repo)](https://github.com/username/repo/releases) -->
<!-- [![License](https://img.shields.io/github/license/username/repo)](LICENSE) -->
<!-- [![Language](https://img.shields.io/github/languages/top/username/repo)](https://github.com/username/repo) -->
<!-- [![Dependency Status](https://img.shields.io/david/username/repo)](https://david-dm.org/username/repo) -->
<!-- [![GitHub stars](https://img.shields.io/github/stars/username/repo?style=social)](https://github.com/username/repo/stargazers) -->
<!-- [![GitHub forks](https://img.shields.io/github/forks/username/repo?style=social)](https://github.com/username/repo/network) -->
[![Made with ❤️](https://img.shields.io/badge/made%20with-%E2%9D%A4-red)](https://github.com/30405208/automation_toolkit)

---

## Description


A simple cli calculator, string formatter and number stats tool.

---

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Features](#features--key-highlights)
- [Configuration](#configuration-optional)
- [API / Reference](#api--reference-if-applicable)
- [Contributing](#contributing)
- [Tests](#tests)
- [License](#license)
- [Acknowledgements](#acknowledgements--credits-optional)

---

## Installation
* Note! You must be on Python 3.14.3 or higher, from python.org, not homebrew.
Check with `python3 --version` outside any virtual environment, like .env or .venv.

### 1. Download and Install

Open your terminal or command prompt, navigate to a folder you can keep the file in, and then:

```shell
git clone https://github.com/30405208/automation_toolkit.git
```
* Now: Navigate to the root of the file using a terminal or command prompt.

### 2. Create and activate virtual environment
In your project folder inside a terminal or command prompt, enter:

- macOS / Linux
```shell
python3 -m venv .venv
source .venv/bin/activate
```

- Windows
```shell
py -m venv .venv
.venv\Scripts\activate
```

- Install the project for editing
```shell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

- To turn off virtual environment:
```shell
deactivate
```

---

## Usage

Activate virtual environment, then:

- Windows
While using (.venv)
```shell
python scripts/calculator.py
```

- macOS / Linux
While using (.venv)
```shell
python3 scripts/calculator.py
```
---

## Features / Key Highlights

<!--Update me -->
- Calculator adapted from:
https://trinket.io/pygame/e51fa16b0b

### Bug fixes / Added features: 
1) Pressing = without another number first no longer crashes the Calculator
2) Layout too large for window, resized
3) Updating % logic ( Originally 1 % = gave the result 13)
4) Adding support for keyboard buttons c, e and q to cancel
5) Prevented the problem of endlessly large or small numbers being calculated or inputted
6) Had decimal point appear when typed
7) Adding light up keys consistently across key press and mouse hover
8) Edit colour scheme

- Feature 2
- Feature 3

---

## Configuration (Optional)
<!-- update -->

Describe any configuration options, environment variables, or settings:

```bash
export PROJECT_SETTING=value
```

<!-- Discuss any dummy files, by default this should be at least .env_example. Explain how to use-->

---

## API / Reference (if applicable)
<!-- update -->

Document classes, functions, endpoints, or modules:

```python
from project_name import main
main.run()
```

---

## Contributing

Guidelines for contributing, reporting issues, or submitting pull requests:

1. Fork the repository
2. Create a branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## Tests

Instructions for running tests:

```bash
pytest
```

---

## License

Elastic License.

Please feel free to use and adapt this code for any reason.

For commercial use (i.e., to generate a direct profit from my work) 
you must first request permission using the link below.

https://github.com/30405208/automation_toolkit/issues/new?assignees=30405208&labels=commercial-request

See license.MD included for more information in /docs/license.md

---

## Acknowledgements / Credits (Optional)

Made in Python
Created by Andy
Assisted by Chat GPT