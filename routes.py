from flask import request
from models import Expense, db
from helpers import success_response, error_response


def register_routes(app):

    @app.route("/")
    def home():

        return "Expense Tracker API is running!"


    @app.route("/expenses")
    def expenses():

        all_expenses = Expense.query.all()

        result = []

        for expense in all_expenses:

            result.append({
                "id": expense.id,
                "category": expense.category,
                "amount": expense.amount,
                "description": expense.description,
                "created_at": expense.created_at
})
            

        return result


    @app.route("/add-expense", methods=["POST"])
    def add_expense():

        data = request.get_json()

        if not data:

            return error_response("No JSON data provided")

        if "category" not in data \
        or "amount" not in data \
        or "description" not in data:

            return error_response("Missing required fields")

        if not isinstance(data["amount"], (int, float)):

            return error_response("Amount must be a number")

        new_expense = Expense(
            category=data["category"],
            amount=data["amount"],
            description=data["description"]
        )

        db.session.add(new_expense)

        db.session.commit()

        return success_response(
            "Expense added successfully",
            201
        )


    @app.route("/delete-expense/<int:id>", methods=["DELETE"])
    def delete_expense(id):

        expense = Expense.query.get(id)

        if not expense:

            return error_response(
                "Expense not found",
                404
            )

        db.session.delete(expense)

        db.session.commit()

        return success_response(
            "Expense deleted successfully"
        )


    @app.route("/update-expense/<int:id>", methods=["PUT"])
    def update_expense(id):

        expense = Expense.query.get(id)

        if not expense:

            return error_response(
                "Expense not found",
                404
            )

        data = request.get_json()

        if not data:

            return error_response(
                "No JSON data provided"
            )

        if "category" not in data \
        or "amount" not in data \
        or "description" not in data:

            return error_response(
                "Missing required fields"
            )

        if not isinstance(data["amount"], (int, float)):

            return error_response(
                "Amount must be a number"
            )

        expense.category = data["category"]
        expense.amount = data["amount"]
        expense.description = data["description"]

        db.session.commit()

        return success_response(
            "Expense updated successfully"
        )