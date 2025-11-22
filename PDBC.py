import mysql.connector 

connection=mysql.connector.connect(
    host='localhost',
    user='root',
    password='dinesh@9912'
)
print(connection)

a=connection.cursor()
a.execute("show databases")
databases = [db[0] for db in a]
i=1
for db in databases:
    print(i,".",db) 
    i+=1  
db_no=int(input("Enter the database number to use: "))
a.execute(f"use {databases[db_no-1]}")
print(f"Using database: {databases[db_no-1]}")
table_name=input("Enter the table name to create: ")
a.execute(f"create table if not exists {table_name}(id int primary key auto_increment,name varchar(20),salary float)")
print(f"{table_name} Table created successfully")

n=int(input(f"Enter the number of records to insert into {table_name} table: "))
for i in range(n):
    name=input("Enter employee name: ")
    salary=float(input("Enter employee salary: "))
    a.execute("insert into employee(name,salary) values(%s,%s)",(name,salary))
    connection.commit()
    print(f"Record {i+1} inserted successfully")
# a.execute("select * from employee")
