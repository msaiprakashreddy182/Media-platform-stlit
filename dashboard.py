class Dashboard:

    def __init__(self, user_data):
        # Assume user_data = (id, name, acc_num, balance, password)
        self.user = list(user_data)

        print(f"Welcome to dashboard dear {self.user[1]}")
        self.menu()

    def menu(self):
        print("\nChoose below features:")
        print("1. Withdraw")
        print("2. Deposit")
        print("3. Check Balance")
        print("4. Logout")

        o = int(input("Choose option: "))

        if o == 1:
            self.withdraw()
        elif o == 2:
            self.deposit()
        elif o == 3:
            self.check_balance()
        else:
            print("Logged out")

    
    def withdraw(self):
        p = input("Enter password: ")
        amt = int(input("Enter withdraw amount: "))

        if p == self.user[4]:
            if amt <= 0:
                print("Enter valid amount")
            elif amt > self.user[3]:
                print("Insufficient funds")
            else:
                self.user[3] -= amt
                self.update_balance()
                print("Remaining balance:", self.user[3])
        else:
            print("Invalid password")

    
    def deposit(self):
        p = input("Enter password: ")
        amt = int(input("Enter deposit amount: "))

        if p == self.user[4]:
            if amt > 0:
                self.user[3] += amt
                self.update_balance()
                print("Updated balance:", self.user[3])
            else:
                print("Invalid amount")
        else:
            print("Invalid password")

    
    def check_balance(self):
        p = input("Enter password: ")

        if p == self.user[4]:
            print("Your balance is:", self.user[3])
        else:
            print("Invalid password")

    
    def update_balance(self):
        from db_connection import cur_obj, db_con_obj

        q = "UPDATE users SET balance = %s WHERE acc_Num = %s AND password = %s"
        d = (self.user[3], self.user[2], self.user[4])

        cur_obj.execute(q, d)
        db_con_obj.commit()     