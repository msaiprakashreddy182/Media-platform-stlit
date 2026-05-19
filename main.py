print("choose one option below")
print("1.register")
print("2.login")

i = input("choose one option from the above: ")

if int(i) == 1:
    from register import register
    r = register()
    r.create_user()

elif int(i) == 2:
    from login import Login
    ac_num_Login = input("enter yr account number: ")
    p_Login = input("enter login password here: ")
    Login(ac_num_Login, p_Login)
