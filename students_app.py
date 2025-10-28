import psycopg2

# Render database details (copy from Render dashboard)
connection = psycopg2.connect(
    host="dpg-d40dhb75r7bs73ad7t5g-a.oregon-postgres.render.com",
    database="mypgdb_56dw",
    user="mypgdb_56dw_user",
    password="wfceuOkRazu4e4nNNFbKAsgctXWhhE0N",
    port="5432"
)
# ash=connection.cursor()
# ash.execute("SELECT version();")
# print("connected",ash.fetchone())                   # rough work
# ash.close()
# connection.close()

cursor = connection.cursor()
cursor.execute("SELECT version();")
print("✅ Connected:", cursor.fetchone())

# cursor.close()
# connection.close()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS students(
                   id SERIAL PRIMARY KEY,
                   name VARCHAR(100),
                   age INT,
                   course VARCHAR(100)
                   )
                   """)
               
connection.commit()
print("created table student")
# cursor.close()
# connection.close()

name=input("Enter student :")
age=int(input("Enter age:"))
course=input("Enter student course")

insert_query="INSERT INTO students (name,age,course)VALUES(%s,%s,%s)"
cursor.execute(insert_query,(name,age,course))
connection.commit()

print("Data Inserted Successfully")

cursor.execute("SELECT * FROM students;")
print(cursor.fetchall)

cursor.close()
connection.close()

