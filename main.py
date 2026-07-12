import sqlite3
import random
import time

def main():
    print("Hello from huffman-cache!")
    init_db()
    seed_db()
    query_start = time.time()
    value, = query_db(1)
    query_end = time.time()
    query_duration = query_end - query_start
    print(value)
    print(f"It took {query_duration} seconds to complete this query")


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
    time.sleep(5)
    with sqlite3.connect("db/datastore.db") as con:
        value = con.execute(f"SELECT value FROM data WHERE id={id}")
    return value.fetchone()

if __name__ == "__main__":
    main()
