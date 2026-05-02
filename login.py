class login:
    def __init__(self,e,p,r):
        retrieve="select * from users "
        from db_connection import cursor
        cursor.execute(retrieve)
        data= cursor.fetchall()
        for i in data:
            if i[2]==e and i[3]==p :
                if r.lower()=="user" :
                    print("login successfull as user")
                    from userdashboard import userdashboard
                    userdashboard(i)
                else:
                    print("login successfull as admin")
                    from admindashboard import admindashboard
                    admindashboard(i)
                
