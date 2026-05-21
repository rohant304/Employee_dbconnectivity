import mysql.connector

class Employee:
    def __init__(self):
        self.conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="employeedb",
            port="3307"
        )
        
        self.cur=self.conn.cursor()
        print("connectivity done sucessfully!!")
        
    def fetch_data(self):
        query="select*from employeesTable"
        self.cur.execute(query)
        
        for row in self.cur.fetchall():
            print(row)
        print("data has fetched sucessfully!!")
        
    def insert_data(self):
        sql="insert into employeesTable values(%s,%s,%s)"
        values=[
            (4,"Rakesh","HR"),
            (5,"Shubham","Sales"),
            (6,"Akshay","CA")
        ]
        self.cur.executemany(sql,values)
        self.conn.commit()
        print("Data insert successfully!!")
    
    def delete_data(self):
        sql="Delete from employeesTable where emp_id=%s"
        value=(4,)
        self.cur.execute(sql,value)
        self.conn.commit()
        print("Data deleted Succesfully")
        
    def close_connectivity(self):
        self.coon.close()
        print("connection is closed")
        
e1=Employee()

print("option\n1.fetch data\n2.insert data\n3.Delete data\n4.Exit.")

option=int(input("Enter option 1/2/3/4:"))
if(option==1):
    e1.fetch_data()
    
elif(option==2):
    e1.insert_data()
    
elif(option==3):
    e1.delete_data()
    
elif(option==4):
    print("Exit")
else:
    print("Invalid option")
    
    
        




