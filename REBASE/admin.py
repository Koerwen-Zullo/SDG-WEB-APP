from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from .models import Report, User, db

# ---------------------------
# Admin Blueprint
# ---------------------------
admin = Blueprint('admin', __name__)


# ---------------------------
# Admin Dashboard
# ---------------------------
@admin.route('/adminhome')
@login_required
def home():
    """
    Displays the admin dashboard with report statistics.
    """
    issued_reports_count = Report.query.count()
    pending_reports_count = Report.query.filter_by(report_status='Pending').count()
    rejected_reports_count = Report.query.filter_by(report_status='Rejected').count()
    accepted_reports_count = Report.query.filter_by(report_status='Accepted').count()
    total_users_count = User.query.count()

    return render_template(
        "admintemplates/admindashboard.html",
        admin=current_user,
        issued_reports_count=issued_reports_count,
        pending_reports_count=pending_reports_count,
        rejected_reports_count=rejected_reports_count,
        accepted_reports_count=accepted_reports_count,
        total_users_count=total_users_count
    )


# ---------------------------
# Pending Reports
# ---------------------------
@admin.route("/pending-reports")
@login_required
def pending_reports():
    """
    Lists all reports ordered by date descending.
    """
    reports = Report.query.order_by(Report.date_of_incident.desc()).all()
    return render_template("admintemplates/adminpendingreports.html", reports=reports)


# ---------------------------
# Rejected Reports
# ---------------------------
@admin.route("/rejected-reports")
@login_required
def rejected_reports():
    """
    Lists all rejected reports.
    """
    reports = Report.query.order_by(Report.date_of_incident.desc()).all()
    return render_template("admintemplates/adminrejectedreports.html", reports=reports)


# ---------------------------
# Accepted Reports
# ---------------------------
@admin.route("/accepted-reports")
@login_required
def accepted_reports():
    """
    Lists all accepted reports.
    """
    reports = Report.query.order_by(Report.date_of_incident.desc()).all()
    return render_template("admintemplates/adminacceptedreports.html", reports=reports)


# ---------------------------
# View Individual Report
# ---------------------------
@admin.route("/issued-reports/<int:report_id>")
@login_required
def view_report(report_id):
    """
    Displays a single report's details.
    """
    report = Report.query.get_or_404(report_id)
    return render_template("admintemplates/adminviewreport.html", report=report)


# ---------------------------
# Update Report Status
# ---------------------------
@admin.route("/update-report/<int:report_id>/<status>")
@login_required
def update_report_status(report_id, status):
    """
    Updates a pending report's status to Accepted or Rejected.
    Adjusts the user's pending and successful report counts.
    """
    report = Report.query.get_or_404(report_id)
    user = report.user

    if report.report_status == "Pending":
        if status == "Accepted":
            report.report_status = "Accepted"
            user.successful_reports += 1
        elif status == "Rejected":
            report.report_status = "Rejected"

        if user.pending_reports > 0:
            user.pending_reports -= 1

        db.session.commit()
        flash(f"Report {status.lower()} successfully.", "success")
    else:
        flash("Report has already been processed.", "warning")

    return redirect(url_for('admin.pending_reports'))


# ---------------------------
# All Users
# ---------------------------
@admin.route("/all-users")
@login_required
def all_users():
    """
    Displays a list of all registered users.
    """
    users = User.query.all()
    return render_template("admintemplates/adminalluser.html", users=users)


# ---------------------------
# View Individual User
# ---------------------------
@admin.route('/user/<int:user_id>')
def view_user(user_id):
    """
    Displays a single user's profile.
    """
    user = User.query.get_or_404(user_id)
    return render_template('admintemplates/adminviewuserprofile.html', user=user)
