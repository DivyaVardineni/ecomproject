print("please sign or register to enter in page :")
print("1.Register")
print("2.Login")

choice=int(input("please enter your option here:"))

if choice==1:
    name=input("enter your name :")
    email=input("enter your email here :")
    password=input("enter your password here :")
    c_password=input("re-enter your password here:")
    role=input("enter your role (user or admin):")
    from register import register
    register(name,email,password,c_password,role)
else:
    email=input("enter your email here :")
    password=input("enter your password here :")
    role=input("enter your role (user or admin):")
    from login import login 
    login(email,password,role)
