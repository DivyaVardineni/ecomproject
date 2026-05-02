class admindashboard:
    def __init__(self,i):
        print(f"welcome to ecom {i[1]} ")
        print("1.Add Product")
        print("2.Update Product")
        print("3.Delete Product")
        print("4.Veiw Products")
        print("5.Check Low Stock")
        print("6.View Orders")
        print("7.Logout")

        

        while True:
            choice=int(input("enter your choice :"))

            if choice==1:
                name=input("enter product name:")
                description=input("enter about product:")
                category=input("enter the category of product :")
                price=float(input("enter price of product :"))
                stock=int(input("enter the stock: "))
                self.addproduct(name,description,category,price,stock)
            elif choice==2:
                pid = int(input("Enter product ID: "))
                price = float(input("Enter new price: "))
                stock = int(input("Enter new stock: "))
                self.updateproduct(pid,price,stock)
            elif choice==3:
                pid = int(input("Enter product ID to delete: "))
                self.deleteproduct(pid)
            elif choice==4:
                self.veiwproduct()
            elif choice==5:
                self.CheckLowStock()
            elif choice==6:
                self.ViewOrders()
            elif choice==7:
                break
            else:
                print("invalid choice")


    def addproduct(self,n,d,c,p,s):
        tc="""CREATE TABLE if not exists products (
        product_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(150),
        description TEXT,
        category VARCHAR(100),
        price DECIMAL(10,2),
        stock INT)"""
        from db_connection import cursor,conn
        cursor.execute(tc)
        indata="insert into products(name,description,category,price,stock) values(%s,%s,%s,%s,%s)"
        data=(n,d,c,p,s)
        cursor.execute(indata,data)
        conn.commit()

    
    def updateproduct(self,id,s,p):
        
        from db_connection import cursor,conn
        query = "UPDATE products SET price=%s, stock=%s WHERE product_id=%s"
        cursor.execute(query, (p, s, id))
        conn.commit()



    def deleteproduct(self,id):
        
        from db_connection import cursor,conn
        cursor.execute("DELETE FROM products WHERE product_id=%s", (id,))
        conn.commit()



    def veiwproduct(self):
        from db_connection import cursor,conn
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
        for p in products:
            print(p)



    def CheckLowStock(self):
        from db_connection import cursor,conn
        cursor.execute("SELECT * FROM products WHERE stock < 5")
        products = cursor.fetchall()

        if products:
            print("Low stock products:")
            for p in products:
                print(p)
        else:
            print("No low stock items")



    def ViewOrders(self):
        pass