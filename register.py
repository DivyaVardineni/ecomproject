class register:
    def __init__(self,n,e,p,cp,r):
        tc="""create table if not exists users(
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100) UNIQUE,
        password VARCHAR(100),
        role ENUM('user', 'admin') DEFAULT 'user'
        )"""
        from db_connection import cursor,conn
        cursor.execute(tc)


        if p==cp:
            indata="insert into users(name,email,password,role ) values(%s,%s,%s,%s)"
            data=(n,e,p,r)
            cursor.execute(indata,data)
            conn.commit()
            if True:
                email=input("enter your email here :")
                password=input("enter your password here :")
                role=input("enter your role (user or admin):")
                from login import login 
                login(email,password,role)
        else:
            print("password and confirm password mismatch please try again....")
        
            
            