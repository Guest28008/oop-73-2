import sqlite3

#A4
connect = sqlite3.connect('data.db')

#Рука с карандашом
cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
        fio VARCHAR(40) NOT NULL,
        age INTEGER NOT NULL,
        hobby TEXT
        
    )
''')

connect.commit()

#CRUD - Create Read Update Delete

def create_user(fio, age, hobby):
    cursor.execute(
        'INSERT INTO users(fio, age, hobby) VALUES (?,?,?)',
        (fio, age, hobby)
    )
    connect.commit()
    print("User created successfully!")

create_user("John Doe", 33, "")



