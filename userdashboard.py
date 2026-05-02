class userdashboard:
    def __init__(self,i):
        print(f"welcome to ecom {i[1]} ")
        print("1.View Products")
        print("2.Search Product")
        print("3.Add to Cart")
        print("4.View Cart")
        print("5.Update Cart")
        print("6.Remove from Cart")
        print("7. Place Order")
        print("8. Cancel Order")
        print("9. Track Orders")
        print("10. Payment History")
        print("11.Logout")

        while True:
            choice=int(input("enter your choice :"))

            if choice==1:
                self.ViewProducts()

            elif choice==2:
                name = input("Enter product name: ")
                self.SearchProduct(name)

            elif choice==3:
                user_id=int(input("enter user id :"))
                pid = int(input("Enter product id: "))
                qty = int(input("Enter quantity: "))
                self.AddtoCart(user_id,pid, qty)

            elif choice==4:
                user_id=int(input("enter user id :"))
                self.ViewCart(user_id)

            elif choice==5:
                user_id=int(input("enter user id :"))
                cid = int(input("Enter cart id: "))
                qty = int(input("Enter new quantity: "))
                self.UpdateCart(cid, qty,user_id)

            elif choice==6:
                user_id=int(input("enter user id :"))
                cid = int(input("Enter cart id: "))
                self.RemovefromCart(cid,user_id)

            elif choice==7:
                user_id=int(input("enter user id :"))
                self.PlaceOrder(user_id)

            elif choice==8:
                user_id=int(input("enter user id :"))
                oid = int(input("Enter order id: "))
                self.CancelOrder(oid,user_id)

            elif choice==9:
                user_id=int(input("enter user id :"))
                self.TrackOrders(user_id)

            elif choice==10:
                user_id=int(input("enter user id :"))
                self.PaymentHistory(user_id)

            elif choice==11:
                break
            else:
                print("invalid choice")
        
    def ViewProducts(self):
        from db_connection import cursor,conn
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
        for p in products:
            print(p)


    def SearchProduct(self,name):
        from db_connection import cursor
        cursor.execute("SELECT * FROM products WHERE name LIKE %s", ('%' + name + '%',))
        for r in cursor.fetchall():
            print(r)


    def AddtoCart(self,user_id,pid,qty):
        from db_connection import cursor, conn
        cursor.execute(
            "INSERT INTO cart(user_id, product_id, quantity) VALUES(%s,%s,%s)",
            (user_id, pid, qty)
        )
        conn.commit()
        print("Added to cart")


    def ViewCart(self,user_id):
        from db_connection import cursor
        cursor.execute("SELECT * FROM cart WHERE user_id=%s", (user_id,))
        for i in cursor.fetchall():
            print(i)


    def UpdateCart(self,cid, qty,user_id):
        from db_connection import cursor, conn
        cursor.execute(
            "UPDATE cart SET quantity=%s WHERE cart_id=%s AND user_id=%s",
            (qty, cid, user_id)
        )
        conn.commit()
        print("Cart updated")


    def RemovefromCart(self,cid,user_id):
        from db_connection import cursor, conn
        cursor.execute(
            "DELETE FROM cart WHERE cart_id=%s AND user_id=%s",
            (cid, user_id)
        )
        conn.commit()
        print("Item removed")


    def PlaceOrder(self,user_id):
        from db_connection import cursor, conn

        cursor.execute("SELECT * FROM cart WHERE user_id=%s", (user_id,))
        cart_items = cursor.fetchall()

        if not cart_items:
            print("Cart is empty")
            return

        for item in cart_items:
            cursor.execute(
                "INSERT INTO orders(user_id, product_id, quantity, status) VALUES(%s,%s,%s,'Placed')",
                (user_id, item[2], item[3])
            )

        cursor.execute("DELETE FROM cart WHERE user_id=%s", (user_id,))
        conn.commit()

        print("Order placed")



    def CancelOrder(self,oid,user_id):
        from db_connection import cursor, conn
        cursor.execute(
            "UPDATE orders SET status='Cancelled' WHERE order_id=%s AND user_id=%s",
            (oid, user_id)
        )
        conn.commit()
        print("Order cancelled")



    def TrackOrders(self,user_id):
        from db_connection import cursor
        cursor.execute("SELECT * FROM orders WHERE user_id=%s", (user_id,))
        for o in cursor.fetchall():
            print(o)


    def PaymentHistory(self,user_id):
        from db_connection import cursor
        cursor.execute("SELECT * FROM payments WHERE user_id=%s", (user_id,))
        data=cursor.fetchall()
        for p in data :
            print(p)
    

        