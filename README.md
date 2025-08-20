# Python Flask DB
A Flask web application that connects to a MySQL database. It provides routes for displaying an index page, searching/selecting students, and viewing course schedules. The app uses Jinja2 templates for rendering HTML.

> **Note:** This was a class project for CS 33007 (Intro to Database Sys Design), Spring 2025, to learn how to use Flask.

## Structure
- `main.py`: Main Flask app
- `templates/`: HTML templates for the web interface

## How to Run
1. Install dependencies:
   ```
   pip install flask flask-mysqldb rich
   ```
2. Configure your MySQL credentials in `main.py`.
3. Run the app:
   ```
   python main.py
   ```

## Licensing
The code in this project is licensed under MIT license.
