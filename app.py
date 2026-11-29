from flask import Flask,render_template,request,redirect,session

from db_config import get_database_connection

# create flask application
app= Flask(__name__)

app.secret_key = 'secret_vs'

#login page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        #Create datbase connection
        connection =get_database_connection()

        #create cursor object
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT * FROM users
            WHERE username = %s AND password = %s    
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()

        connection.close()

        #check if user is authenticated

        if user:
            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            #if user present in session redirect to the dashboard
            return redirect('/')

        else:
            return render_template(
                'login.html',
                error='Invalid Username of Password'
            )
    return render_template(
        'login.html',
        error =None
    )

#Logout Route

@app.route('/logout')

def logout():

    session.clear()

    return redirect('/login')

#Dashboard Page (Home page)
@app.route('/')
def home():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #Create database connection
    connection=get_database_connection()

    #Create Cursor object
    cursor = connection.cursor()

    #total students

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )
    total_students=cursor.fetchone()[0]

    #total tasks
    
    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
    )
    total_tasks=cursor.fetchone()[0]

    #total attendance records
        
    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
    )
    total_attendance=cursor.fetchone()[0]

    #total task assignments
            
    cursor.execute(
        "SELECT COUNT(*) FROM student_tasks"
    )
    total_assignments=cursor.fetchone()[0]

    #close database connection

    cursor.close()
    connection.close()

    # Load dashboard page
    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )


@app.route('/add_student/',methods=['GET','POST'])
def add_student():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')


    if request.method == "POST":

        #Create database connection
        connection = get_database_connection()
        
        #cretate cursor object
        cursor = connection.cursor()

        #get form data
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mob_no']
        course_name = request.form['course_name']
        email = request.form['email']
        
        #SQL insert query to add student

        query = """
            INSERT INTO students
            ( 
                first_name,
                last_name,
                gender,
                mob_no,
                email,
                course_name,
                adm_date
                )
                VALUES
                (%s, %s, %s, %s, %s, %s, CURDATE())
            """

        # Execute query

        cursor.execute(
            query,
            (
                first_name,
                last_name,
                gender,
                mobile_number,
                email,
                course_name
            )
        )

        #save changes

        connection.commit()

        #close connection

        cursor.close()

        connection.close()

        #redirect to student list page
        return redirect('/students')

    #Load page

    return render_template('add_student.html')

#student List Page

@app.route('/students')
def students():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query to fetch all students

    query = """
        SELECT * FROM students
        ORDER BY std_id DESC
        """

    # execute query
    cursor.execute(query)

    #fetch all students
    students_list = cursor.fetchall()

    #close connection
    cursor.close()
    connection.close()

    #send data to html page
    return render_template(
        'students.html',
        students = students_list
    )

@app.route('/edit_student/<int:std_id>', methods=['GET','POST'])
def edit_student(std_id):

    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    
    #create database connection
    connection = get_database_connection()

    #Create cursor object
    cursor = connection.cursor(dictionary=True)

    #check form submission
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mob_no']
        course_name = request.form['course_name']
        email = request.form['email']

        #sql update query
        query = """
            UPDATE students
            SET
                first_name= %s,
                last_name= %s,
                gender= %s,
                mob_no= %s,
                email= %s,
                course_name=%s
            WHERE std_id= %s
        """

        cursor.execute(
            query,
            (
                first_name,
                last_name,
                gender,
                mobile_number,
                email,
                course_name,
                std_id
            )
        )

        #save changes
        connection.commit()

        #close connections
        cursor.close()

        connection.close()

        #redirect to student list
        return redirect('/students')      

# fetch existing student data
    query="""
        SELECT * from students
        WHERE std_id= %s
    """ 

    cursor.execute(query,(std_id,))

#fetch single student
    student = cursor.fetchone()

#close connection     
    cursor.close()

    connection.close()

    if student is None:
        return "Student not found", 404

# Display edit student HTML page with existing data
    return render_template(
        'edit_student.html', student=student
    )

#delete student route
@app.route('/delete_student/<int:std_id>')
def delete_student(std_id):

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create cursor object

    cursor = connection.cursor()

    #
    query="""
        DELETE FROM students
        WHERE std_id=%s
        """
    cursor.execute(query, (std_id,))

    #save changes
    connection.commit()

    cursor.close()
    connection.close()

    return redirect('/students')

#attendance page
@app.route('/attendance',methods=['GET', 'POST'])
def attendance():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')
        
    #create database connection
    connection=get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    #save attendance details from the attendance form
    if request.method == 'POST':
        
        #get form data
        std_id= request.form['std_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form['remarks']

        #sql insert query
        query = """
            INSERT INTO attendance
            (
                std_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES
            (%s, %s, %s, %s)
        """

        #execute query
        cursor.execute(
            query,
            (
                std_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        #save changes
        connection.commit()
        
        cursor.close()
        connection.close()

        #redirect to attendance page
        return redirect('/attendance')

    #fetch all students
    query ="""

        SELECT  * FROM students ORDER BY first_name ASC
        """
    cursor.execute(query)

    #fetch students
    student_list = cursor.fetchall()

    #close connection
    cursor.close()
    connection.close()

    #load page
    return render_template(
        'attendance.html',
        students=student_list
    )

#attendance report page
@app.route('/attendance_report')
def attendance_report():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    
    #create datbase connection 
    connection = get_database_connection()

    #create cursorn object 
    cursor = connection.cursor(dictionary=True)

    #sql query with inner join
    query = """
        SELECT
            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,

            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance
        INNER JOIN students
            ON attendance.std_id = students.std_id

        ORDER BY attendance.attendance_id DESC
    """

    cursor.execute(query)

    #fetch attendance records
    attendance_list =cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'attendance_report.html',
        attendance_record=attendance_list
    )

#Add Task Page

@app.route('/add_task', methods=['GET', 'POST'])
def add_tasks():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    
    #save task
    if request.method == 'POST':

        #Get form data
        task_name = request.form['task_name']
        task_description = request.form['task_description']
        due_date = request.form['due_date']
        maximum_marks = request.form['maximum_marks']

        # create database connection
        connection = get_database_connection()

        # create cursor object
        cursor = connection.cursor()

        #sql INSERT QUERY
        query = """
            INSERT INTO tasks
            (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
            VALUES 
            (%s, %s, %s, %s)
        """

        # execute query
        cursor.execute(
            query,
            (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
        )

         #save changes
        connection.commit()

        #close connection     
        cursor.close()

        connection.close()
        
        #redirect to attendance page
        return redirect('/tasks')

    return render_template('add_task.html')

#task list page

@app.route('/tasks')
def tasks():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    #sql query to retrieve all tasks
    query = """
        SELECT * FROM tasks
        ORDER BY task_id DESC
    """

    cursor.execute(query)

    #fetch tasks list
    task_list = cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    #load page
    return render_template(
        'tasks.html',
        tasks=task_list
    )


#assign task to student

@app.route('/assign_task', methods=['GET', 'POST'])
def assign_task():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection =get_database_connection()

    #cursor object
    cursor = connection.cursor(dictionary=True)

    #save assignment
    if request.method == 'POST':
    
        #Get form data
        std_id = request.form['std_id']
        task_id = request.form['task_id']
        submission_status = request.form['submission_status']
        marks_obtained = request.form['marks_obtained']
        remarks = request.form['remarks']
    
            
        #sql INSERT QUERY
        query = """
                INSERT INTO student_tasks
                (
                    std_id,
                    task_id,
                    submission_status,
                    marks_obtained,
                    remarks,
                    submission_date
                )
                VALUES 
                (%s, %s, %s, %s, %s, CURDATE())
        """
    
        # execute query
        cursor.execute(
            query,
            (
                std_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )
    
        #save changes
        connection.commit()

        cursor.close()
        connection.close()
            
        #redirect to student tasks report page
        return redirect('/student_tasks')

    #fetch students list
    cursor.execute("""
        SELECT * FROM students
        ORDER BY first_name ASC
    """)

    student_list =cursor.fetchall()

    #fetch tasks list
    cursor.execute("""
            SELECT * FROM tasks
            ORDER BY task_name ASC
        """)
    
    task_list =cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    #load page
    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )

#student Task Report
@app.route('/student_tasks')
def student_tasks():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create object
    cursor = connection.cursor(dictionary=True)

    #sql query with multiple joins
    query ="""
    SELECT 

        student_tasks.student_task_id,
        student_tasks.submission_status,
        student_tasks.marks_obtained,
        student_tasks.submission_date,
        student_tasks.remarks,

        students.first_name,
        students.last_name,
        tasks.task_name,
        tasks.maximum_marks

    FROM student_tasks student_tasks

    INNER JOIN students
        ON student_tasks.std_id = students.std_id

    INNER JOIN tasks
        ON student_tasks.task_id = tasks.task_id

    ORDER BY student_tasks.student_task_id DESC

"""

    cursor.execute(query)

    #fetch records
    task_records = cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    #load page
    return render_template(
        'student_tasks.html',
        task_records=task_records
    )

#attendance Summary
@app.route('/attendance_summary')
def attendance_summary():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    # create cursor object
    cursor =connection.cursor(dictionary=True)

    query ="""
        SELECT 
            attendance_date,

            COUNT(attendance_id) AS total_records,

            SUM(
                CASE
                    WHEN attendance_status = 'Present'
                    THEN 1
                    ELSE 0
                END

            ) AS total_present,

            SUM(
                CASE
                    WHEN attendance_status = 'Absent'
                    THEN 1
                    ELSE 0
                END
        
            ) AS total_absent,

            SUM(
                CASE
                    WHEN attendance_status = 'Leave'
                    THEN 1
                    ELSE 0
                END
        
            ) AS total_leave

            FROM attendance

            GROUP BY attendance_date

            ORDER BY attendance_date DESC
    
    """

    cursor.execute(query)

    #fetch records
    attendance_summary_records = cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    )

#performance report page

@app.route('/performance_report')
def performance_report():

    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create databse connection
    connection =get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    #sql query with GROUP BY and aggregate functions
    query ="""
        SELECT 

            students.std_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_tasks.student_task_id) AS total_tasks,

            SUM(student_tasks.marks_obtained) AS total_marks,

            AVG(student_tasks.marks_obtained) AS average_marks,

            SUM(
                CASE
                    WHEN student_tasks.submission_status = 'Submitted'
                    THEN 1
                    ELSE 0
                END
            ) AS submitted_tasks
        FROM students

        LEFT JOIN student_tasks
            ON students.std_id=student_tasks.std_id

        GROUP BY
            students.std_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
                            
    """
            
    cursor.execute(query)
            
    #fetch records
    performance_records = cursor.fetchall()
            
    #close connection
    cursor.close()
            
    connection.close()
            
    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )
            
if __name__=='__main__':
    app.run(debug=True)