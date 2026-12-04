from datetime import date
from os import path
import random

from flask import Flask, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from werkzeug.security import generate_password_hash

# ---------------------------
# Database setup
# ---------------------------
db = SQLAlchemy()
DB_NAME = "database.db"
# ---------------------------
# Flask App Factory
# ---------------------------
def createApp():
    """
    Creates and configures the Flask app.
    Sets up the database, login manager, and registers blueprints.
    """
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'bM3o1S2Le9SQjWG'
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{DB_NAME}"
    app.config["SESSION_PERMANENT"] = False

    # Initialize database
    db.init_app(app)

    # Import models after db initialization
    from .models import User, Admin

    # Import and register blueprints
    from .views import views
    from .auth import auth
    from .admin import admin
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')
    app.register_blueprint(admin, url_prefix='/admin')  

    # Create database and default accounts
    createDatabase(app)

    # ---------------------------
    # Login Manager Setup
    # ---------------------------
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = "error"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        """
        Load a user based on the session role.
        """
        role = session.get('role')
        if role == 'user':
            return User.query.get(int(user_id))
        elif role == 'admin':
            return Admin.query.get(int(user_id))
        return None

    return app


# ---------------------------
# Database Creation
# ---------------------------
def createDatabase(app):
    """
    Creates the SQLite database and default admin/user accounts if they don't exist.
    """
    from .models import Admin, User

    db_path = path.join('REBASE', DB_NAME)
    if not path.exists(db_path):
        with app.app_context():
            db.create_all()

            # Default admin accounts
            if not Admin.query.filter_by(email="kenkenzullo801@gmail.com").first():
                admin_user = Admin(
                    username="Admin1",
                    display_name="Administrator1",
                    email="kenkenzullo801@gmail.com",
                    password=generate_password_hash("admin123", method='pbkdf2:sha256')
                )
                db.session.add(admin_user)

            if not Admin.query.filter_by(email="angelcamatadinglasan@gmail.com").first():
                admin_user = Admin(
                    username="Admin2",
                    display_name="Administrator2",
                    email="angelcamatadinglasan@gmail.com",
                    password=generate_password_hash("admin123", method='pbkdf2:sha256')
                )
                db.session.add(admin_user)

            if not Admin.query.filter_by(email="han.mri1204@gmail.com").first():
                admin_user = Admin(
                    username="Admin3",
                    display_name="Administrator3",
                    email="han.mri1204@gmail.com",
                    password=generate_password_hash("admin123", method='pbkdf2:sha256')
                )
                db.session.add(admin_user)
        

            if not Admin.query.filter_by(email="dmaicaangela@gmail.com").first():
                admin_user = Admin(
                    username="Admin4",
                    display_name="Administrator4",
                    email="dmaicaangela@gmail.com",
                    password=generate_password_hash("admin123", method='pbkdf2:sha256')
                )
                db.session.add(admin_user)
                
            db.session.commit()

            # Default user account
            if not User.query.filter_by(email="koerwenzullo@gmail.com").first():
                new_user = User(
                    first_name="Koerwen",
                    middle_name="Gadian",
                    last_name="Zullo",
                    username="koerwengz",
                    email="koerwenzullo@gmail.com",
                    contact_number="09637679856",
                    address="Barangay Itlugan, Rosario, Batangas",
                    password=generate_password_hash("koerwenzullo", method='pbkdf2:sha256'),
                    date_of_birth=date(2005, 7, 23),
                    pending_reports=0,
                    successful_reports=0
                )
                db.session.add(new_user)

            for i in range(1, 16):
                username = f"user{i}"
                email = f"user{i}@example.com"
                contact_number = f"0912{random.randint(1000000,9999999)}"
                if not User.query.filter_by(username=username).first():
                    user = User(
                        first_name=f"First{i}",
                        middle_name=f"Middle{i}",
                        last_name=f"Last{i}",
                        username=username,
                        email=email,
                        contact_number=contact_number,
                        address=f"{i} Main Street",
                        password=generate_password_hash("password123", method='pbkdf2:sha256'),
                        date_of_birth=date(1990+i, 1, 1),
                        pending_reports=0,
                        successful_reports=0
                    )
                    db.session.add(user)
            db.session.commit()
