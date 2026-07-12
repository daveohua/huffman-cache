import sqlite3
import random

def main():
    print("Hello from huffman-cache!")
    init_db()
    seed_db()
    value, = query_db(1)
    print(value)


def init_db():
    with sqlite3.connect("db/datastore.db") as con:
        schema = open("db/schema.sql").read()
        con.executescript(schema)
        print("Database initialised")

def seed_db():
    with sqlite3.connect("db/datastore.db") as con:
        for i in range(1000):
            value = random.random()
            con.execute(f"INSERT INTO data (value) VALUES ({value})")

def query_db(id):
    with sqlite3.connect("db/datastore.db") as con:
        value = con.execute(f"SELECT value FROM data WHERE id={id}")
    return value.fetchone()

if __name__ == "__main__":
    main()
