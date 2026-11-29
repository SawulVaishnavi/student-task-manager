import mysql.connector

#Function for Database connection

def get_database_connection():

    #Database Connection Details
    connection=mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="43TNxefJwk1LmMM.root",
        password="xoC6U1VHzpx924YF",
        database="student_task_manager",
        port=4000

    )

    return connection