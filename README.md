# Personal Expense Tracker

- **Course:** SE307 – Programming With Python
- **Topic Code:** SE307-01
- **Project Type:** Individual

## Student

| Name | Student Number | GitHub Username |
|------|----------------|-----------------|
| Sude Gökşin | 230201047 | sudegksn |

## About The Project

This small python app tracks user’s daily expenses to allow users to see what they are spending their money on. The user has the ability to add and delete expenses. The user can also list and filter expenses by category or month. User will have the ability to view a monthly summary as well as pie and bar charts for the month.

## Features

- Add, List and delete expenses
- Filter expenses by category or month
- Monthly summary (category total and biggest expense)
- Pie chart and bar chart (using matplotlib)
- Saves the information into a json file

## Install and Use

Python 3 is needed

```
git clone https://github.com/sudegksn/personal-expense-tracker.git
cd personal-expense-tracker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed_data.py
python main.py
```

The `seed_data.py` script can be used to generate sample data (overwriting the `expenses.json` file).

## Directory structure

| File | What it does |
|------|--------------|
| `main.py` | Contains the main menu and all the functions to manage the expenses. |
| `storage.py` | Loads the expenses from the json file and saves any changes. |
| `charts.py` | Makes the pie and bar charts (using matplotlib). |
| `seed_data.py` | Populates some example data for the program. |
| `requirements.txt` | The library needed to run the program. |

## Design Decisions

- I chose JSON to store the expenses because it’s easily understood by humans and is uncomplicated.
- I put file operations in `storage.py` to keep the code organized.
- I separated chart functions into `charts.py` to keep the main file manageable.
- I’m currently validating inputs for dates to prevent the user from putting in dates that are invalid.
- I check the expense number before deleting to verify that I’m deleting the correct expense.
- I used `.strip().capitalize()` to make categories like Food and food count as the same category.

## Testing

I tested the program manually with different inputs:

| Test | Result |
|------|--------|
| Invalid date such as 2026-02-31 | Rejected |
| Invalid amount such as abc, -20 or 0 | Rejected |
| Empty category | Rejected |
| Delete number 0, 99 or abc | Nothing is deleted |
| Filter Food and food | Same result |
| Restart the program | Expenses are still saved |
| Month without expenses | Shows a message without crashing |
| Show charts | Charts open correctly |

## Limitations and Future Work

There are some things that can be improved in the future.

- The program accepts nan and inf as amounts.
- Expenses cannot be edited.
- I would eventually like to incorporate an edit expense feature.
- Other features I would like to add are the ability to set and display warnings on the budget and export the list of expenses as a CSV.

## Data

The expenses in this program are fake and simulated for testing purposes. No real expense or bank info has been stored on this system.

## Contributions

This was a solo project. I’ve done everything on this project, including building the framework and test cases.

## External Libraries and AI Tools

- **Matplotlib:** Created bar and pie charts.
- **ChatGPT:** Explaining various concepts in Python, helping me with code reviews and README text, as well as finding errors in my code.
- **Claude:** Planning the project, explaining concepts, reviewing and testing my code, suggesting fixes, and preparing the README outline and formatting. It also gave me a few short pieces of code, such as the loop that finds the highest expense.

## Video

Coming soon.