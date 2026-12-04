from flask import Blueprint, render_template, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from .models import User, Admin
from flask_login import login_user, login_required, logout_user, current_user
from .forms import ChangePasswordForm, RegisterForm, LoginForm

# ---------------------------
# Auth Blueprint
# ---------------------------
auth = Blueprint('auth', __name__)


# ---------------------------
# Login Route
# ---------------------------
@auth.route('/login', methods=['GET', 'POST'])
def login():
    """
    Handles login for both users and admins.
    Sets session role to differentiate between user/admin.
    """
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower()).first()
        admin = Admin.query.filter_by(email=form.email.data.lower()).first()

        # Check user credentials
        if user and check_password_hash(user.password, form.password.data):
            session['role'] = 'user'
            login_user(user, remember=False)
            flash(f"Successfully Logged In! Welcome Back  {current_user.first_name} ")
            return redirect(url_for('views.home'))

        # Check admin credentials
        elif admin and check_password_hash(admin.password, form.password.data):
            session['role'] = 'admin'
            login_user(admin, remember=False)
            return redirect(url_for('admin.home'))

        else:
            flash("Invalid email or password", category="error")

    return render_template("login.html", form=form, user=current_user, admin=current_user)


# ---------------------------
# Logout Route
# ---------------------------
@auth.route('/log-out')
@login_required
def logout():
    """
    Logs out the current user/admin and clears session data.
    """
    logout_user()
    session.clear()
    return redirect(url_for('auth.login'))


# ---------------------------
# Change Password Route
# ---------------------------
@auth.route('/change-password', methods=['GET', 'POST'])
@login_required
def changePassword():
    """
    Allows a logged-in user to change their password.
    Validates the current password and hashes the new one before updating.
    """
    form = ChangePasswordForm()

    if form.validate_on_submit():
        # Check current password
        if not check_password_hash(current_user.password, form.current_password.data):
            flash("Current password is incorrect.", "error")
        else:
            # Update password
            current_user.password = generate_password_hash(form.new_password.data)
            db.session.commit()
            flash("Password updated successfully.", "success")
            return redirect(url_for('views.profile'))

    # Render the change password form (on GET or if validation fails)
    return render_template("changepassword.html", form=form, user=current_user)



# ---------------------------
# Registration Route
# ---------------------------
@auth.route('/register', methods=['GET', 'POST'])
def register():
    """
    Handles new user registration using RegisterForm.
    Hashes password before storing in the database.
    """
    form = RegisterForm()

    if form.validate_on_submit():
        new_user = User(
            profile_photo="default.png",
            first_name=form.first_name.data,
            middle_name=form.middle_name.data,
            last_name=form.last_name.data,
            username=form.username.data,
            email=form.email.data,
            contact_number=form.contact_number.data,
            address=form.address.data,
            password=generate_password_hash(form.password.data, method='pbkdf2:sha256'),
            date_of_birth=form.date_of_birth.data
        )

        db.session.add(new_user)
        db.session.commit()

        # Force logout to clear any previous session
        logout_user()
        flash('Account created successfully! Login again to verify account existence', category='success')
        return redirect(url_for('auth.login'))

    return render_template("register.html", form=form, user=current_user)
