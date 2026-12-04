from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, DateField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, Length, Regexp, ValidationError, EqualTo
from flask_wtf.file import FileField, FileAllowed, FileRequired
from .models import User

# ---------------------------
# Custom Validators
# ---------------------------
def email_already_exist(form, field):
    """Check if email is already registered for new users."""
    if User.query.filter_by(email=field.data).first():
        raise ValidationError("Email already registered.")

def username_already_exist(form, field):
    """Check if username is already taken."""
    if User.query.filter_by(username=field.data).first():
        raise ValidationError("Username already exists.")

def contact_number_already_exist(form, field):
    """Check if contact number is already registered."""
    if User.query.filter_by(contact_number=field.data).first():
        raise ValidationError("Contact number already registered.")

def change_email_already_exist(form, field):
    """Check email uniqueness when editing profile (skip if unchanged)."""
    if field.data != current_user.email:
        if User.query.filter_by(email=field.data).first():
            raise ValidationError("Email is already registered.")

# ---------------------------
# Registration Form
# ---------------------------
class RegisterForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=20)])
    middle_name = StringField('Middle Name', validators=[Length(max=20)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=20)])
    username = StringField('Username', validators=[DataRequired(), Length(max=20), username_already_exist])
    email = StringField('Email', validators=[DataRequired(), Email(), email_already_exist])
    contact_number = StringField('Contact Number', validators=[DataRequired(), Length(max=20), contact_number_already_exist])
    address = StringField('Address', validators=[DataRequired(), Length(max=255)])
    password = PasswordField(
        'Password',
        validators=[
            DataRequired(),
            Regexp(r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[!@#$%^&*()_+{}:"<>?]).+$',
                   message="Password must include a letter, a number, and a special symbol."),
            Length(max=255)
        ]
    )
    date_of_birth = DateField('Date of Birth', format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField('Sign Up')

# ---------------------------
# Login Form
# ---------------------------
class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Log In')

# ---------------------------
# Change Password Form
# ---------------------------
class ChangePasswordForm(FlaskForm):
    current_password = PasswordField("Current Password", validators=[DataRequired()])
    new_password = PasswordField("New Password", validators=[DataRequired()])
    confirm_password = PasswordField("Confirm New Password", validators=[DataRequired(), EqualTo('new_password')])
    submit = SubmitField("Save Password")

# ---------------------------
# Edit Profile Form
# ---------------------------
class EditProfileForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(max=20)])
    middle_name = StringField('Middle Name', validators=[Length(max=20)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(max=20)])
    username = StringField('Username', validators=[DataRequired(), Length(max=20), username_already_exist])
    email = StringField('Email', validators=[DataRequired(), Email(), change_email_already_exist])
    contact_number = StringField('Contact Number', validators=[DataRequired(), Length(max=20), contact_number_already_exist])
    address = StringField('Address', validators=[DataRequired(), Length(max=100)])
    date_of_birth = DateField('Date of Birth', format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField('Save Changes')

# ---------------------------
# Incident Report Form
# ---------------------------
class ReportIncidentForm(FlaskForm):
    incident = SelectField(
        "Type of Incident",
        choices=[
            ("Clogged/Damaged Canals", "Clogged/Damaged Canals"),
            ("Blocked Drainage", "Blocked Drainage"),
            ("Broken Bridges", "Broken Bridges"),
            ("Fallen Trees", "Fallen Trees"),
            ("Stray or Dead Animals in Public Areas", "Stray or Dead Animals in Public Areas"),
            ("Flood Occurances(Low to Severe)", "Flood Occurances(Low to Severe)"),
            ("Damaged Roofs/Posts/Signage", "Damaged Roofs/Posts/Signage"),
            ("Broken Streetlights", "Broken Streetlights"),
            ("Road Hazards & Damaged Community Facilities(Damaged Sidewalks, Waiting Sheds...)", "Road Hazards & Damaged Community Facilities(Damaged Sidewalks, Waiting Sheds...)"),
            ("Exposed electric Wirings", "Exposed electric Wirings"),
            ("Unsafe Structures", "Unsafe Structures")
        ]
    )
    date_of_incident = DateField('Date of Incident', format='%Y-%m-%d', validators=[DataRequired()])
    location = TextAreaField('Location of the incident', validators=[DataRequired(), Length(max=255)])
    file = FileField('Upload Picture', validators=[FileRequired(), FileAllowed(['jpg', 'png', 'jpeg'], "Only .jpg, .png, .jpeg allowed")])
    description = TextAreaField('Description of the incident', validators=[DataRequired(), Length(max=255)])
    submit = SubmitField('Submit Report')
