# Spending Analyser
![Tests](https://github.com/adryzcab/spending-analyser/actions/workflows/tests.yml/badge.svg)

A Python tool that analyses, categorises, and visualises personal spending to take the guesswork out of budgeting.

## Motivation
I'm not the type to track my expenses. I do everything in my head, rounding up, estimating, and simply hoping my budget is still on track.
This project helps me see exactly where my money goes and how much I spend each month.

## Setup
Requires Python 3.11.

```
python -m venv .venv
```

Activate the virtual environment:

- Windows: `.venv\Scripts\activate`
- Mac/Linux: `source .venv/bin/activate`

Then install:

```
pip install -e .
pip install pytest
```

Run the tests with:

```
pytest
```

## Usage
Run `run.py` with one or more HSBC CSV exportss.
Transactions are saved to a local SQLite database (`data/spending.db`),
and a monthly summary of income, spending and net is printed for
everything stored so far.

```
python run.py <csv> [<csv> ...]
```

Each month, run it with just your new statement:

```
python run.py data/sample/hsbc_overlap_2.csv
```

Notes:
- Each statement must overlap the previous one by at least one day,
  otherwise it's rejected to avoid missing transactions.
- A statement's last day is held back (it may be incomplete) and is
  added from the next statement.
- Adding the same statement twice has no effect.
- The database file is git-ignored, so your bank data is never committed.

### Labelling
Review transactions and confirm or correct their categories:

```
python label.py
```

It shows every "Other" transactions, then a random sample of rule-labelled ones. For "Other" transactions, a model trained on my your previous labels suggests a category with its confidence, e.g. 'model: Eating out (48%)'.

Press Ente to keep the current category, 'a' to accept the suggestion, type a category to change it, 's' to skip, 'q' to quit. Reviewed transactions are saved as manual labels, which are never overwritten when the keyword rules change. If there aren't enough labels yet, labelling works without suggestions.

## Category model
A Naive Bayes text classifier (scikit-learn) learns categories from
transaction descriptions, using manual labels only.

| Evaluation (5-fold cross-validation) | Model | Majority-class baseline |
|---|---|---|
| Familiar merchants | 85% ± 3% | 47% |
| Unseen merchants (grouped by merchant) | 53% ± 10% | 48% |

The model is good at recognising merchants it has seen before, but weak on
new ones. Confidence thresholds weren't reliable enough to fill in
categories automatically, so the model only suggests; a person confirms
every label.

## Planned Features
- [x] Load and clean bank transaction CSV
- [x] Categorise transactions
- [x] Analyse and visualise spending
- [x] Combine multiple CSVs with de-duplication
- [x] Store transactions in SQLite, with manual category corrections
- [x] Add new statements to the database without duplicates
- [x] Review and correct categories by hand.
- [ ] Automatically ingest new CSVs from a folder
- [ ] Interactive dashboard
- [x] ML-based category suggestions during labelling
- [ ] Automatic categorisation for confident predictions

## Tech Stack
Python, pandas, matplotlib, SQLite, pytest, scikit-learn

## Status
🚧 In progress