import sqlite3

def main():
    print("Hello from huffman-cache!")
    init_db()

def init_db():
    con = sqlite3.connect("db/datastore.db")
    schema = open("db/schema.sql").read()
    con.executescript(schema)
    print("Database initialised")

if __name__ == "__main__":
    main()
