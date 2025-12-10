CREATE TABLE "user" (
    id SERIAL PRIMARY KEY,
    profile_photo VARCHAR(255) DEFAULT 'default.png',
    first_name VARCHAR(255),
    middle_name VARCHAR(255),
    last_name VARCHAR(255),
    username VARCHAR(255) UNIQUE,
    email VARCHAR(255) UNIQUE,
    contact_number VARCHAR(255) UNIQUE,
    address VARCHAR(255),
    password VARCHAR(255),
    date_of_birth DATE,
    pending_reports INTEGER DEFAULT 0,
    successful_reports INTEGER DEFAULT 0
);

CREATE TABLE report (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES "user"(id),
    incident VARCHAR(255),
    date_of_incident DATE,
    location VARCHAR(255),
    file VARCHAR(255),
    description TEXT,
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    report_status VARCHAR(255) DEFAULT 'Pending'
);

CREATE TABLE admin (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    display_name VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
