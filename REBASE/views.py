from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from .models import Report
from .forms import EditProfileForm, ReportIncidentForm
from . import db
import os

views = Blueprint('views', __name__)

# ---------------------------
# Home & About Pages
# ---------------------------
@views.route('/')
@views.route('/home')
@login_required
def home():
    """Render the main home page."""
    return render_template("home.html", user=current_user)

@views.route('/aboutus')
def aboutus():
    """Render the About Us page."""
    return render_template("aboutus.html", user=current_user)

@views.route('/sdglist')
def sdgList():
    """Render the SDG list page."""
    return render_template("sdglist.html", user=current_user)

# ---------------------------
# User Profile Pages
# ---------------------------
@views.route("/profile")
@login_required
def profile():
    """Display the current user's profile."""
    return render_template("viewprofile.html", user=current_user)

@views.route("/edit-profile", methods=["GET", "POST"])
@login_required
def editProfile():
    """Edit user profile details, including profile photo."""
    if request.method == "POST":
        # Update text fields
        current_user.first_name = request.form.get("first_name", "").title()
        current_user.middle_name = request.form.get("middle_name", "").title()
        current_user.last_name = request.form.get("last_name", "").title()
        current_user.username = request.form.get("username")
        current_user.email = request.form.get("email", "").lower()
        current_user.contact_number = request.form.get("contact_number")
        current_user.address = request.form.get("address", "").title()

        # Handle profile photo upload
        file = request.files.get("profile_photo")
        if file and file.filename != "":
            filename = secure_filename(file.filename)
            upload_folder = os.path.join(current_app.root_path, "static", "images")
            os.makedirs(upload_folder, exist_ok=True)
            file_path = os.path.join(upload_folder, filename)
            file.save(file_path)
            current_user.profile_photo = filename  # Save filename to DB

        db.session.commit()
        flash("Profile updated successfully!", "success")
        return redirect(url_for('views.profile'))

    return render_template("editprofile.html", user=current_user)

# ---------------------------
# Incident Reporting
# ---------------------------
@views.route("/report", methods=["GET", "POST"])
@login_required
def report():
    """Allow users to submit incident reports with file upload."""
    form = ReportIncidentForm()

    if form.validate_on_submit():
        file = form.file.data
        filename = secure_filename(file.filename)

        # Save uploaded image
        upload_folder = os.path.join(current_app.root_path, "static", "images")
        os.makedirs(upload_folder, exist_ok=True)
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)

        # Create new report
        new_report = Report(
            user_id=current_user.id,
            incident=form.incident.data,
            date_of_incident=form.date_of_incident.data,
            location=form.location.data,
            file=filename,
            description=form.description.data
        )
        current_user.pending_reports += 1

        db.session.add(new_report)
        db.session.commit()

        flash('Reported successfully! Please wait for admin confirmation.', category="success")
        return redirect(url_for('views.home'))

    return render_template("report.html", form=form, user=current_user)
