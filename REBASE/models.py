from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

# ---------------------------
# User Model
# ---------------------------
class User(db.Model, UserMixin):
    """
    Represents a normal user in the system.
    Tracks profile info and report statistics.
    """
    id = db.Column(db.Integer, primary_key=True)
    profile_photo = db.Column(db.String(255), default="default.png")

    first_name = db.Column(db.String(255))
    middle_name = db.Column(db.String(255))
    last_name = db.Column(db.String(255))

    @property
    def full_name(self):
        """Returns the full name, including middle name if present."""
        parts = [self.first_name]
        if self.middle_name:
            parts.append(self.middle_name)
        parts.append(self.last_name)
        return " ".join(parts)

    username = db.Column(db.String(255), unique=True)
    email = db.Column(db.String(255), unique=True)
    contact_number = db.Column(db.String(255), unique=True)
    address = db.Column(db.String(255))
    password = db.Column(db.String(255))
    date_of_birth = db.Column(db.Date)

    pending_reports = db.Column(db.Integer, default=0)
    successful_reports = db.Column(db.Integer, default=0)


# ---------------------------
# Report Model
# ---------------------------
class Report(db.Model):
    """
    Represents an incident report submitted by a user.
    Stores incident details, files, and status.
    """
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    incident = db.Column(db.String(255))
    date_of_incident = db.Column(db.Date)
    location = db.Column(db.String(255))
    file = db.Column(db.String(255))
    description = db.Column(db.Text)
    created_date = db.Column(db.DateTime, default=func.now())
    report_status = db.Column(db.String(255), default="Pending")

    # Relationship to User
    user = db.relationship('User', backref=db.backref('reports', lazy=True))


# ---------------------------
# Admin Model
# ---------------------------
class Admin(db.Model, UserMixin):
    """
    Represents an admin account with elevated privileges.
    """
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    display_name = db.Column(db.String(255), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
