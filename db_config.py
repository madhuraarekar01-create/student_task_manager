import mysql.connector 

# Database connection details
def get_database_connection():

    connection = mysql.connector.connect(
      host = "localhost",
      user = "root",
      password = "12345678",
      database = "student_task_manager"

    )   

    return connection 