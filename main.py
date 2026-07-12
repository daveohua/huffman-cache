import sqlite3
import random
import time

def main():
    cache = {}
    print("Hello from huffman-cache!")
    db = DB("db/datastore.db", "db/schema.sql")
    db.seed()
    query_start = time.time()
    value = db.query(1, cache)
    query_end = time.time()
    query_duration = query_end - query_start
    print(value)
    print(f"It took {query_duration} seconds to complete this query")
    # with caching
    db.cache(1, cache)
    query_start_2 = time.time()
    value = db.query(1, cache)
    query_end_2 = time.time()
    query_duration_2 = query_end_2 - query_start_2
    print(value)
    # TODO: query_duration_2 seems to be query_duration + however long it takes to query with caching
    print(f"It took {query_duration_2} seconds to complete this query with caching")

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
