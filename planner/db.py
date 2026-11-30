import sqlite3
from pathlib import Path

def connect(db_path: str | Path = "planner.db") -> sqlite3.Connection:
    """This function will create and return a connection to our sqlite3 database, foreign keys 
    need to be turned on because they are off by default in sqlite3, it takes a path variable,
    we can also pass ":memory:" for the variable for tests if we want to create a temporary db in ram while
    we run specific tests, it defaults to planner.db"""

    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db(conn: sqlite3.Connection) -> None:
    """This function runs schema.sql on whatever connection you hand it. It can be used by tests 
    and for the initial database creation"""

    #Locating the schema file
    schema_path = Path(__file__).resolve().parent.parent / "schema.sql"
    #Getting the schema into text
    schema_sql = schema_path.read_text(encoding="utf-8")
    #Executes the schema and makes a db
    conn.executescript(schema_sql)
    #Saves the db for this connection
    conn.commit()

def load_graph(conn: sqlite3.Connection) -> dict[str, list[tuple[str, int]]]:
    """This function will create a dictionary of airport codes as keys and the tuples of
    (neighbor, distance) as values using our sqlite3 database connection""" 

    cursor = conn.cursor()
    cursor.execute("SELECT code FROM airports ORDER BY code;")
    graph = {}
    #Creating an empty list for every airport in case one does not have an incoming and outgoing route
    for (code, ) in cursor.fetchall():
        graph[code] = []

    cursor.execute(
        """
        SELECT
            origin.code AS origin_code,
            destination.code AS destination_code,
            routes.distance_km
        FROM routes
        JOIN airports AS origin ON origin.id = routes.origin_airport_id
        JOIN airports AS destination ON destination.id = routes.destination_airport_id
        ORDER BY origin_code, destination_code
        """
    )

    for origin_code, destination_code, distance_km in cursor.fetchall():
        graph[origin_code].append((destination_code, distance_km))
        graph[destination_code].append((origin_code, distance_km))

    cursor.close()
    return graph