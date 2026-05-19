class register:

    def __init__(self):
        from db_connection import cur_obj

        queryCreatingTable = """
        CREATE TABLE IF NOT EXISTS users(
            customer_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL UNIQUE,
            acc_Num VARCHAR(16) NOT NULL UNIQUE,
            balance DECIMAL(10,2) NOT NULL,
            password VARCHAR(16) NOT NULL
        )
        """
        cur_obj.execute(queryCreatingTable)

    def create_user(self):
        name = input("Enter your name: ")
        acc_num = input("Enter your account number: ")
        balance = input("Enter first balance: ")
        password = input("Enter your password: ")
        c_p = input("Confirm your password: ")

        if password == c_p:
            q = "INSERT INTO users(name, acc_Num, balance, password) VALUES (%s, %s, %s, %s)"
            d = (name, acc_num, balance, password)

            from db_connection import db_con_obj, cur_obj
            cur_obj.execute(q, d)
            db_con_obj.commit()

            print("User registered successfully...")

            from login import Login
            ac_num_login = input("Enter your account number: ")
            p_login = input("Enter your login password: ")

            Login(ac_num_login, p_login)

        else:
            print("Password not matched!")