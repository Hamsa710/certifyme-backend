from flask import Flask
from models import db
from flask_cors import CORS

from routes.auth import auth_bp
from routes.opportunity import opp_bp

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'secret'

db.init_app(app)

with app.app_context():
    db.create_all()

# ✅ Register REAL APIs
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(opp_bp, url_prefix="/opportunity")

# OPTIONAL
@app.route("/")
def home():
    return "Backend is running!"

if __name__ == "__main__":
    app.run(debug=True)