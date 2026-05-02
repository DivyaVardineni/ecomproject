import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Divya@801",
    database="ecom"
)
cursor=conn.cursor()
print("connection successful....")