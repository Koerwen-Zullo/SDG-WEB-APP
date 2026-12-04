<div align="center">

<!-- Animated Neon Header Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:090d16,50:6a00f4,100:00f5d4&height=200&section=header&text=SDG%20WEB%20APP&fontSize=48&fontColor=00f5d4&fontAlignY=38&desc=Community%20SDG%20Reporting%20%26%20Management%20Platform&descAlignY=58&descColor=ff007f" width="100%" />

<!-- Neon Typing Tagline -->
<a href="https://github.com/Koerwen-Zullo/SDG-WEB-APP">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00F5D4&center=true&vCenter=true&width=680&lines=Full-Stack+Python+(Flask+%2B+SQLite+%2B+Jinja2);UN+Sustainable+Development+Goals+Civic+Reporting;Role-Based+User+Portal+%26+Admin+Moderation+Suite;Evidence+Uploads%2C+Profile+Management+%26+Status+Tracking" alt="Typing SVG" />
</a>

<br/>

<!-- Neon Shields.io Badges -->
![Python](https://img.shields.io/badge/PYTHON-FLASK-090d16?style=for-the-badge&logo=python&logoColor=00f5d4&labelColor=141b2d&color=00f5d4)
![SQLite](https://img.shields.io/badge/DATABASE-SQLITE-090d16?style=for-the-badge&logo=sqlite&logoColor=00bbf9&labelColor=141b2d&color=00bbf9)
![HTML5](https://img.shields.io/badge/TEMPLATES-JINJA2%20%2F%20HTML5-090d16?style=for-the-badge&logo=html5&logoColor=ff007f&labelColor=141b2d&color=ff007f)
![CSS3](https://img.shields.io/badge/STYLING-CUSTOM%20CSS3-090d16?style=for-the-badge&logo=css3&logoColor=9b5de5&labelColor=141b2d&color=9b5de5)

</div>

---

## `⚡` Project Glimpse

**SDG Web App (REBASE)** is a full-stack **Python (Flask + SQLite)** civic reporting web application designed around the **17 United Nations Sustainable Development Goals (SDGs)**. It enables community members to submit visual issue reports (such as blocked drains, damaged infrastructure, and local hazards) mapped to specific SDGs, while providing administrators with a dedicated moderation dashboard to review, accept, or reject submissions.

> [!NOTE]
> **Repository Architecture:** Modular Flask application factory (`REBASE/__init__.py`) with Blueprint routing (`views.py`, `auth.py`, `admin.py`), WTForms validation (`forms.py`), SQLAlchemy ORM models (`models.py`), and a local SQLite instance (`instance/database.db`).

---

## `✦` What Was Built (Core Architecture)

| Layer | Implemented Highlights |
| :--- | :--- |
| **`🔐` Authentication & Accounts** | User registration, login, password updates, and profile customization (`auth.py`, `forms.py`) backed by Jinja2 views (`login.html`, `register.html`, `viewprofile.html`, `editprofile.html`, `changepassword.html`). |
| **`🌍` SDG Issue Reporting** | Interactive reporting workflow (`views.py`, `report.html`, `sdglist.html`) covering all 17 UN Sustainable Development Goals with client-side image preview/upload scripts (`uploadfile.js`, `uploadpfp.js`). |
| **`🛡️` Admin Moderation Suite** | Role-separated administrative panel (`admin.py`, `admintemplates/`) to inspect user profiles (`adminalluser.html`, `adminviewuserprofile.html`) and triage reports across **Pending**, **Accepted**, and **Rejected** queues. |
| **`🗄️` SQLAlchemy & SQLite Layer** | Relational data models (`models.py`) initialized via `REBASE/__init__.py` and persisted in `instance/database.db`. |
| **`🎨` Modular UI & Assets** | Component-scoped stylesheets (`static/css/*.css`), responsive Jinja2 base layouts (`base.html`, `adminbase.html`), SDG goal badges (`sdg1.png`–`sdg17.png`), and team showcase (`aboutus.html`). |

---

## `🧬` System Flow

```mermaid
flowchart LR
    subgraph Client [Jinja2 + Custom CSS / JS Client]
        Public[Home / SDG Directory / About]
        UserUI[User Dashboard<br/>Submit Report & Edit Profile]
        AdminUI[Admin Portal<br/>Pending / Accepted / Rejected Queues]
    end

    subgraph Server [Flask Application - REBASE Blueprints]
        AuthBP[auth.py<br/>Session & Credentials]
        ViewsBP[views.py<br/>SDG Catalog & Report Submission]
        AdminBP[admin.py<br/>Report Moderation & User Audit]
        Forms[forms.py & models.py<br/>Validation & ORM]
    end

    DB[(SQLite<br/>instance/database.db)]
    Static[(static/images<br/>Evidence & Avatars)]

    Public --> ViewsBP
    UserUI --> AuthBP
    UserUI --> ViewsBP
    AdminUI --> AdminBP
    AuthBP & ViewsBP & AdminBP --> Forms
    Forms <--> DB
    ViewsBP --> Static
