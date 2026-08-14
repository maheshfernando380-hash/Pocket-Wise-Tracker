# PocketWise – Personal Expense Tracker

PocketWise is a simple desktop application developed using Python and Tkinter. It helps users record, organize, and manage their daily personal expenses in an easy way.

The application stores expense details in a CSV file, so the saved data remains available even after the program is closed.

## Features

* Add new expenses
* Record date, description, category, and amount
* View all expenses in a table
* Filter expenses by category
* Delete selected expenses
* Automatically calculate the total amount spent
* Save expense records in a CSV file
* Simple and user-friendly graphical interface
* No database required

## Technologies Used

* Python
* Tkinter
* CSV
* datetime

## Expense Categories

The application includes several expense categories:

* Food
* Transport
* Education
* Shopping
* Bills
* Health
* Other

## How to Run the Project

Make sure Python 3 is installed on your computer.

Clone or download this repository and open the project folder.

Run the following command:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

The PocketWise desktop application will open automatically.

## Project Structure

```text
PocketWise-Personal-Expense-Tracker/
│
├── main.py
├── expenses.csv
└── README.md
```

### main.py

Contains the complete Python code and application interface.

### expenses.csv

Stores the saved expense records.

### README.md

Contains information about the project and instructions for running it.

## Data Storage

PocketWise uses a CSV file to store expense information.

Each expense contains:

```text
Date
Description
Category
Amount
```

New expense records are automatically saved to `expenses.csv`.

## Main Functions

The user can add a new expense by entering the date, description, amount, and category.

Saved expenses are displayed in a table where users can view and manage their records.

The category filter can be used to display expenses belonging to a selected category.

Users can also select and delete unwanted expense records.

The application automatically calculates and displays the total amount spent.

## Purpose of the Project

The main purpose of this project is to practice basic Python programming and GUI development while creating a useful personal expense management application.

This project demonstrates concepts such as:

* Functions
* Classes and objects
* File handling
* CSV data management
* Input validation
* Tkinter GUI components
* Event handling

## Future Improvements

The project can be improved in the future by adding:

* Monthly expense reports
* Charts and graphs
* Budget limits
* Search functionality
* Login system
* Database storage
* Export to PDF or Excel