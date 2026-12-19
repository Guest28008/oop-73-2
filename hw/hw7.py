import sqlite3

connect = sqlite3.connect('store.db')

cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(50) NOT NULL,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL
    )
''')
connect.commit()


def create_product(name, price, quantity):
    cursor.execute(
        'INSERT INTO products(name, price, quantity) VALUES (?, ?, ?)',
        (name, price, quantity)
    )
    connect.commit()
    print(f"Товар '{name}' добавлен!")
    return cursor.lastrowid


def read_products():
    cursor.execute('SELECT * FROM products')
    products = cursor.fetchall()

    if not products:
        print("Товаров нет")
        return

    print("Список товаров:")
    for product in products:
        print(f"  id: {product[0]} | {product[1]} | цена: {product[2]} | количество: {product[3]}")


def update_product(id, price):
    cursor.execute(
        'UPDATE products SET price = ? WHERE id = ?',
        (price, id)
    )
    connect.commit()
    if cursor.rowcount == 0:
        print(f"Товар с id {id} не найден")
    else:
        print(f"Цена товара с id {id} изменена на {price}")


def delete_product(id):
    cursor.execute(
        'DELETE FROM products WHERE id = ?',
        (id,)
    )
    connect.commit()
    if cursor.rowcount == 0:
        print(f"Товар с id {id} не найден")
    else:
        print(f"Товар с id {id} удалён")


phone_id = create_product("Телефон", 25000, 10)
laptop_id = create_product("Ноутбук", 60000, 5)
mouse_id = create_product("Мышь", 800, 30)
print()

read_products()
print()

update_product(phone_id, 23000)
delete_product(mouse_id)
print()

read_products()
connect.close()
