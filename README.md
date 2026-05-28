# Expense Tracker API

A backend REST API built with Flask and SQLite for managing expenses.

---

## Features

- REST API with Flask
- SQLite database integration
- CRUD operations
- JSON request handling
- Modular project structure
- Centralized validation helpers
- Automatic timestamps for expense creation

---

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Postman

---

## Installation

Clone the repository:

```bash
git clone https://github.com/ahwallace-dev/expense-tracker-api.git
```

Move into the project folder:

```bash
cd expense-tracker-api
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
python app.py
```

---

## API Endpoints

### Get All Expenses

GET `/expenses`

Returns all stored expenses.

Example Response:

```json
[
    {
        "id": 1,
        "category": "Games",
        "amount": 70,
        "description": "Steam",
        "created_at": "Wed, 27 May 2026 19:19:24 GMT"
    }
]
```

---

### Add Expense

POST `/add-expense`

Example JSON:

```json
{
    "category": "Food",
    "amount": 20,
    "description": "Pizza"
}
```

---

### Update Expense

PUT `/update-expense/<id>`

Example JSON:

```json
{
    "category": "Food",
    "amount": 30,
    "description": "Big pizza"
}
```

---

### Delete Expense

DELETE `/delete-expense/<id>`

Deletes an expense by ID.

---

## Project Structure

```text
expense-tracker-api/
│
├── app.py
├── models.py
├── routes.py
├── helpers.py
├── requirements.txt
├── README.md
├── .gitignore
├── instance/
│   └── expenses.db
```

---

## Future Improvements

- User authentication
- Frontend integration
- Deployment to cloud platform
- Expense analytics dashboard

---

## Author

GitHub: https://github.com/ahwallace-dev