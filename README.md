# Personal Finance Tracker

A command-line personal finance tracking tool built in Python that helps you log transactions, categorize spending, and visualize your financial health.

## Features
- Add income and expense transactions
- Automatic categorization (Income, Housing, Food, Transport, Entertainment, Other)
- Financial summary with total income, expenses, net savings, and savings rate
- View all transactions in chronological order
- Data persists between sessions via CSV storage

## How to Run
python project.py

## Usage
1. Choose option 1 to add a transaction
2. Enter the date (or press Enter for today)
3. Choose a category
4. Enter the amount and description
5. Choose option 2 to view your financial summary
6. Choose option 3 to view all transactions

## Example Output
===== Personal Finance Tracker =====

Add Transaction
View Summary
View All Transactions
Exit

========== FINANCIAL SUMMARY ==========

Total Income:    $2,500.00

Total Expenses:  $450.00

Net Savings:     $2,050.00

Savings Rate:    82.0%
--- Expenses by Category ---

Food            $150.00

Housing         $200.00

Transport       $100.00

## Libraries Used
- `csv` — reading and writing transaction data
- `datetime` — automatic date stamping
- `pytest` — unit testing

## Project Structure
finance/

project.py          # main program

test_project.py     # pytest tests

transactions.csv    # auto-generated transaction storage

README.md           # this file