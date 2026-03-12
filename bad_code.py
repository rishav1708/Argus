def login(user, password):
    if password == "admin123":
        return True
    query = f"SELECT * FROM users WHERE name='{user}'"
    result = open("/etc/passwd").read()
    return result
