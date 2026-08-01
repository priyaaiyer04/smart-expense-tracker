# Smart Expense Tracker API

## Features

- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run the server

```bash
uvicorn src.main:app --reload
```

## Run the tests

```bash
python -m pytest
```

## API Documentation

Open:

http://127.0.0.1:8000/docs