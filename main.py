import sqlite3
import random
import time

def main():
    cache = {}
    print("Hello from huffman-cache!")
    db = DB("db/datastore.db", "db/schema.sql")
    db.seed()
    value, duration = profile(lambda: db.query(1, cache))
    print(value)
    print(f"It took {duration} seconds to complete this query")
    # with caching
    db.cache(1, cache)
    value, duration = profile(lambda: db.query(1, cache))
    print(value)
    print(f"It took {duration} seconds to complete this query with caching")

def profile(func):
    func_start = time.time()
    return_value = func()
    func_end = time.time()
    duration = func_end - func_start
    return (return_value, duration)

class DB:
    def __init__(self, db_file, schema_file):
        self.con_handler = lambda: sqlite3.connect(db_file)

        with self.con_handler() as con:
            schema = open(schema_file).read()
            con.executescript(schema)
            print("Database initialised")
    
    def seed(self):
        with self.con_handler() as con:
            values = [(random.random(),) for i in range(1000)]
            con.executemany("INSERT INTO data (value) VALUES (?)", values)
    
    def cache(self, id, cache: dict):
        with self.con_handler() as con:
            value, = con.execute(f"SELECT value FROM data WHERE id={id}").fetchone()
        cache[id] = value

    def query(self, id, cache: dict):
        value = cache.get(id)
        if value is None:
            with self.con_handler() as con:
                time.sleep(5)
                value, = con.execute(f"SELECT value FROM data WHERE id={id}").fetchone()
        return value

if __name__ == "__main__":
    main()
