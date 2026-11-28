# Python Fundamentals and Setup – Internship Task 1

## Overview
This project demonstrates Python environment setup and core Python fundamentals through small, beginner-friendly programs and a mini project.

## Topics covered
1. Hello World
2. Variables and data types
3. Input and output
4. Arithmetic, comparison and logical operators
5. Strings and string methods
6. Conditional statements
7. For and while loops
8. Lists, tuples, sets and dictionaries
9. Functions, parameters and return values
10. Exception handling
11. File handling
12. Classes, objects and methods
13. Modules
14. Git and GitHub workflow
15. Student Result Manager mini project

## Requirements
- Python 3
- VS Code or another code editor
- Git (for version control)

No third-party Python packages are needed.

## Setup
1. Install Python 3 from https://www.python.org/downloads/
2. During Windows installation, select **Add Python to PATH**.
3. Install Visual Studio Code from https://code.visualstudio.com/
4. Open this folder in VS Code.
5. Open Terminal > New Terminal.
6. Check Python:

```bash
python --version
```

If that does not work on Windows, try:

```bash
py --version
```

## Run examples
From the project root, run:

```bash
python hello_world.py
python 01_basics/variables_datatypes.py
python 01_basics/input_output.py
python 01_basics/operators.py
python 01_basics/strings.py
python 02_control_flow/conditions.py
python 02_control_flow/loops.py
python 03_data_structures/collections.py
python 04_functions/functions.py
python 05_files_errors/exception_handling.py
python 05_files_errors/file_handling.py
python 06_oop_modules/student_class.py
python 06_oop_modules/math_module_demo.py
python 07_mini_project/student_result_manager.py
```

On Windows, use `py` instead of `python` if required.

Some programs ask for input. Follow the prompts in the terminal.

## Git and GitHub
Create a new empty GitHub repository, for example `python-fundamentals-setup-task1`. In the terminal opened in this folder, run:

```bash
git init
git add .
git commit -m "Complete Python Fundamentals and Setup Task 1"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-fundamentals-setup-task1.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use your actual repository URL. If Git asks for your identity, configure it:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## Evidence to capture
Add genuine screenshots to the `screenshots/` folder:
- Python version in terminal
- Hello World program output
- At least two fundamental example outputs
- Student Result Manager output
- GitHub repository page showing uploaded folders and files

## Submission checklist
- [ ] Python is installed and version checked
- [ ] All example programs have been run
- [ ] Mini project has been run and tested
- [ ] Screenshots are genuine and added
- [ ] README and REPORT have been completed
- [ ] GitHub repository contains the complete project
- [ ] Correct GitHub URL is submitted

## Learning note
Understand each program and be prepared to explain its purpose. Do not claim that a program was executed unless you have run it yourself.
