from flask import Flask
from models import db
from routes import register_routes

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///expenses.db"

db.init_app(app)

register_routes(app)

with app.app_context():

    db.create_all()

app.run(debug=True)