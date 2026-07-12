import sqlite3
import random
import time

def main():
    cache = {}
    print("Hello from huffman-cache!")
    init_db()
    seed_db()
    query_start = time.time()
    value = query_db(1, cache)
    query_end = time.time()
    query_duration = query_end - query_start
    print(value)
    print(f"It took {query_duration} seconds to complete this query")
    # with caching
    cache_db(1, cache)
    query_start = time.time()
    value = query_db(1, cache)
    query_end = time.time()
    query_duration = query_end - query_start
    print(value)
    print(f"It took {query_duration} seconds to complete this query with caching")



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

def cache_db(id, cache):
    with sqlite3.connect("db/datastore.db") as con:
        query = con.execute(f"SELECT value FROM data WHERE id={id}")
        value, = query.fetchone()
    cache[id] = value


def query_db(id, cache):
    if id in cache.keys():
        value = cache[id]
    else:
        with sqlite3.connect("db/datastore.db") as con:
            time.sleep(5)
            query = con.execute(f"SELECT value FROM data WHERE id={id}")
            value, = query.fetchone()
    return value

if __name__ == "__main__":
    main()
