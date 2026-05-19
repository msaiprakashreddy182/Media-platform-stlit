import mysql.connector
db_con_obj=mysql.connector.connect(
    host="localhost",
    user="root",
    database="oops_project_with_pdbc",
    password="1818"
)
cur_obj=db_con_obj.cursor()
#cur_obj.execute(query_Creating_Table)

print("db connected successfully...")