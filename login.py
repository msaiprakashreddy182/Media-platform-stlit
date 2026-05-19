class Login:

    def __init__(self, an, p):
        from db_connection import cur_obj

        fetchQuery = "SELECT * FROM users"
        cur_obj.execute(fetchQuery)
        usersData = cur_obj.fetchall()

        found = False  

        for i in usersData:
            if i[2] == an and i[4] == p:
                print(f"Login successful {i[1]}")
                from dashboard import Dashboard
                Dashboard(i)
                found = True
                break

        if not found:
            print("Invalid credentials")    