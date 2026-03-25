from curses import curs_set
import pymysql

conn = pymysql.connect(
    host="*",
    user="root",
    password="*",
    database="*"
)

cursor = conn.cursor()

# users_data = [
#     ('Amy', 'password123', '138****8001'),
#     ('Bob', 'password456', '138****8002'),
#     ('Charlie', 'password789', '138****8003')
# ]

# for username,password,phone in users_data:
#     cursor.execute(
#         "INSERT INTO user (username,password,phone) VALUES (%s,%s,%s)",
#         (username,password,phone))

# conn.commit()

# cursor.execute('SELECT id, username, phone, status, DATE_FORMAT(create_time, "%Y-%m-%d %H:%i:%s") as create_time, DATE_FORMAT(update_time, "%Y-%m-%d %H:%i:%s") as update_time FROM user ORDER BY  username ASC,create_time DESC')
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

class User:
    def __init__(self,id,username,phone,status,
    create_time,update_time) :
        self.id = id
        self.username = username
        self.phone = phone
        self.status = status
        self.create_time = create_time
        self.update_time = update_time

    def __str__(self):
        return f"User(id={self.id},username={self.username},phone={self.phone},status={self.status},create_time={self.create_time.strftime('%Y-%m-%d %H:%M:%S')},update_time={self.update_time.strftime('%Y-%m-%d %H:%M:%S')})"

cursor.execute('SELECT id, username, phone, status, create_time, update_time FROM user ORDER BY create_time DESC, username ASC')
rows = cursor.fetchall()
users = [User(*row) for row in rows]
for user in users:
    print(user)

cursor.close()
conn.close()