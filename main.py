#! /usr/bin/python3
from flask import Flask, render_template, request
from flask_mysqldb import MySQL
from rich import print

app = Flask(__name__)


app.config['MYSQL_HOST'] = '---hidden---'
app.config['MYSQL_USER'] = '---hidden---'
app.config['MYSQL_PASSWORD'] = '---hidden---'
app.config['MYSQL_DB'] = '---hidden---'

mysql = MySQL(app) 

@app.route('/')
def index():
    return render_template('index.html')
    
@app.route('/student', methods=['GET', 'POST'])
def studentSelect():
    cursor = mysql.connection.cursor()

    # Fetch department names for the dropdown
    cursor.execute("SELECT dept_name FROM department")
    departments = [row[0] for row in cursor.fetchall()]

    if request.method == 'GET':
        search_query = request.args.get('search', '')  # Get the search query from the URL
        search_type = request.args.get('type', 'name')  # Determine the type of search (default is 'name')
        if search_query:
            if search_type == 'name':
                # Use regex to search for names
                cursor.execute("SELECT * FROM student WHERE name REGEXP %s", [f"\\b{search_query}"])
            elif search_type == 'id':
                # Use regex to search for IDs
                cursor.execute("SELECT * FROM student WHERE id REGEXP %s", [f"\\b{search_query}"])
        else:
            # Fetch all students if no search query is provided
            cursor.execute("SELECT * FROM student")
        data = cursor.fetchall()
        cursor.close()
        return render_template('student.html', data=data, search_query=search_query, search_type=search_type, departments=departments)

    if request.method == 'POST':
        myId = request.form['id']
        myName = request.form['name']
        myDept = request.form['dept_name']
        if 'transfer_student' in request.form:
            myTotCred = request.form.get('tot_cred', 0)
        else:
            myTotCred = 0 
        # Validate that the department exists
        cursor.execute("SELECT COUNT(*) FROM department WHERE dept_name = %s", [myDept])
        dept_exists = cursor.fetchone()[0]
        if not dept_exists:
            cursor.close()
            return "Error: Department does not exist. Please provide a valid department name.", 400

        # Insert the new student record
        cursor.execute("INSERT INTO student VALUES (%s, %s, %s, %s)", [myId, myName, myDept, myTotCred])
        mysql.connection.commit()

        # Fetch updated data after insertion
        cursor.execute("SELECT * FROM student")
        data = cursor.fetchall()
        cursor.close()
        return render_template('student.html', data=data, departments=departments)

@app.route('/schedule', methods=['GET'])
def studentSchedule():
    cursor = mysql.connection.cursor()

    search_query = request.args.get('id', '')  # Get the student ID from the URL

    # Fetch years for the dropdown
    cursor.execute("SELECT DISTINCT year FROM takes WHERE id = %s", [search_query])
    years = [row[0] for row in cursor.fetchall()]

    # Fetch student name
    cursor.execute("SELECT DISTINCT name FROM student WHERE id = %s", [search_query])
    student = cursor.fetchone()[0]

    cursor.execute("SELECT * FROM takes WHERE id = %s", [search_query])
    data = cursor.fetchall()

    cursor.close()
    return render_template('schedule.html', data=data, years=years, student=student)

# app.run(host='0.0.0.0', port=5000)
app.run(port=5000)