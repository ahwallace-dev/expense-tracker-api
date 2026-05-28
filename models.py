from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Expense(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    category = db.Column(db.String(50))

    amount = db.Column(db.Float)

    description = db.Column(db.String(200))

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )