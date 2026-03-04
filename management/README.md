🏫 High School Management System

A robust Django-based web application designed to manage student records, teacher assignments, and academic grading.
🚀 Features

    Custom User Roles: Separate dashboards for Admins, Teachers, and Students.

    Student Management: Track student IDs, personal details, and academic progress.

    Grading System: Teachers can assign and update scores for specific subjects.

    Secure Authentication: Built-in login/logout system using Django's security framework.

🛠️ Installation & Setup

Follow these steps to get the project running on your local machine:
1. Clone the Project

Open your terminal and navigate to your project folder:
2. Install Dependencies

Ensure you have Python and Django installed:
3. Initialize the Database

Run migrations to build the database tables:
4. Seed Initial Data

Use the custom command to populate the database with test students and teachers:
5. Create an Admin Account

To access the "Principal" dashboard:
6. Run the Server

Visit http://127.0.0.1:8000/ in your browser.
🔑 Default Credentials (After Seeding)
📂 Project Structure

    school_project/: Main project configuration and URLs.

    management/: The core app containing models for Users, Students, and Grades.

    templates/: HTML files for the login page and dashboards.

    static/: CSS and Images for the frontend.

📝 License

This project is open-source and available for educational purposes.