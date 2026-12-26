# 🐍 Python Practice Projects

Welcome to my **Python Practice Projects** repository!  

This is a **public learning repository** dedicated strictly to practicing Python programming, strengthening core logic, and experimenting with problem-solving concepts. Every file committed here is written for hands-on practice and continuous improvement.

---

## 📌 Purpose of This Repository
* Practice core Python fundamentals (variables, data types, loops, conditionals, functions, strings, and file handling).
* Build small, functional command-line tools from scratch.
* Track my coding progress over time through regular commits.
* Maintain a clean archive of practice scripts that can be revisited and improved.

> **Note:** Since this repository is strictly for learning and practice, scripts here are intentionally simple and may not include production-level features like encryption, databases, or advanced error handling.

---

## 📂 Repository Contents

### 1. `password_checker.py` — Password Strength Validator CLI
An interactive command-line tool that continuously prompts the user for a password and validates it against a set of basic security rules.

#### Features
* **Continuous input loop** using `while True` so users can test multiple passwords in one session.
* **Clean exit option**: Type `exit` (case-insensitive) at any time to stop the program.
* **Detailed validation feedback** that tells the user exactly which criteria are missing:
  * Minimum length of **8 characters**
  * At least one **letter** (`a–z`, `A–Z`)
  * At least one **digit** (`0–9`)
  * At least one **symbol** (`@`, `#`, `$`, etc., via Python's `string.punctuation`)
* **Confirmation message** when a password satisfies all conditions.

#### How to Run
Make sure you have Python 3 installed, then run:

```bash
python password_checker.py
