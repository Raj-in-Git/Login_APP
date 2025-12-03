import pyodbc

username = "Raj"
password = "Raj@127"
email = "Raj@gmail.com"

conn_str = ('DRIVER={ODBC Driver 17 for SQL Server};SERVER=BAND-C-00164\\SQLEXPRESS;DATABASE=login;UID=raj;PWD=#@Raj270598$')

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()
cursor.execute('SELECT * FROM accounts WHERE username = ? AND password = ?', (username, password))
account = cursor.fetchone()
print(account)
if account:
    print("Data is fetched")
    print(f"Username: {account[1]}")  # Assuming 'username' is 2nd column (index 1)
    print(f"Email: {account[3]}")     # Adjust index based on your table columns
else:
    print("No Data")
cursor.close()
conn.close()



# try:
#     cursor.execute('SELECT * FROM accounts WHERE username = ? AND password = ?', (username, password))
#     account = cursor.fetchone()
#     if account:
#         print("Data is fetched")
#     # cursor.execute('INSERT INTO accounts (username, password, email) VALUES (?,?,?);', (username, password, email))
#     # conn.commit()
#     # print("Data Inserted, 1 row Affected")

# except pyodbc.Error as ex:
#     sqlstate = ex.args[1]
#     print(f"Database error: {sqlstate}")