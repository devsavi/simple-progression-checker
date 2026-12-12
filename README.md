# Simple Progression Checker

A Python application for entering student credit totals, determining the relevant progression outcome, displaying a graphical histogram, and saving each result.

The program accepts PASS, DEFER, and FAIL credits in the allowed increments. It validates the entries and the total, prints a summary and individual records, creates a text file of the results, and opens a histogram window.

![CLI responses](./image1.png)

## Features

- Validates integer credit values
- Accepts only `0`, `20`, `40`, `60`, `80`, `100`, or `120` credits
- Checks that PASS, DEFER, and FAIL credits add up to `120`
- Determines the progression outcome for each student
- Allows multiple records to be entered in one run
- Displays total outcomes for the session
- Creates a histogram using Python graphics
- Prints records from an in-memory list and from a text file
- Clears and replaces `progression_data.txt` at the start of each run

## Progression Outcomes

| PASS credits | FAIL credits | Outcome |
|---|---|---|
| 120 | Any valid combination totaling 120 | `Progress` |
| 100 | 20 or fewer | `Progress (module trailer)` |
| 80 or fewer | 80 or more | `Exclude` |
| Any remaining valid combination | Any remaining valid value | `Module retriever` |

## Requirements

- Python 3.10 or later
- The `graphics.py` package
- A graphical desktop environment for the histogram window

The `graphics.py` package provides the `graphics` module used by the application. It can be installed with:

```powershell
python -m pip install graphics.py
```

## Installation

Clone or download this repository, open it in VS Code, and run the following commands from the project directory:

```powershell
python -m venv .venv
& ".\.venv\Scripts\Activate.ps1"
python -m pip install graphics.py
```

If PowerShell blocks virtual environment activation, allow scripts for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
& ".\.venv\Scripts\Activate.ps1"
```

## Running the Project

Run the application from the project directory:

```powershell
python progress_checker.py
```

Alternatively, use the included VS Code task:

1. Open the Command Palette with `Ctrl+Shift+P`.
2. Select **Tasks: Run Task**.
3. Choose **Run progression checker**.

## Using the Application

1. Enter the student's PASS credits.
2. Enter the student's DEFER credits.
3. Enter the student's FAIL credits.
4. The three values must total exactly `120`.
5. The application prints the student's outcome.
6. Enter `y` to add another student, or `q` to finish.
7. Review the outcome totals, list of records, and histogram.
8. Click inside the histogram window to close it.

For example:

```text
Enter your total PASS credits: 120
Enter your total DEFER credits: 0
Enter your total FAIL credits: 0
Progress
```

The CLI will also display validation messages when needed:

- `Integer required` - the value was not an integer
- `Out of range` - the value was not in the accepted list
- `Total incorrect` - PASS, DEFER, and FAIL did not total `120`
- `Please enter 'y' or 'q'.` - the continuation response was invalid

## CLI Output

After quitting, the application prints a summary, all entered records, and the text-file records in the terminal.

![CLI output example](./image1.png)

## Histogram

Selecting `q` opens a histogram containing one bar for each outcome:

- Progress
- Trailer
- Retriever
- Excluded

The bars are scaled relative to the largest outcome count.

![Histogram example](./image2.png)

## Output File

Each run creates or replaces `progression_data.txt` in the project directory.

Example content:

```text
Progress - 120, 0, 0
Module retriever - 80, 40, 0
Exclude - 40, 0, 80
Module retriever - 60, 20, 40
```

## Project Structure

```text
simple-progression-checker/
├── progress_checker.py    # Main application
├── progression_data.txt   # Saved records from the latest run
├── image1.png             # CLI response screenshot
├── image2.png             # Histogram screenshot
├── README.md              # Project documentation
└── .vscode/
    └── tasks.json         # VS Code run task
```
