from planner import db
from planner.graph import dijkstra
import sqlite3
import unittest

#Run python3 -m unittest -v from linux terminal

class TestDB(unittest.TestCase):

    def setUp(self):
        """#Runs automatically before each test method, create test airport network"""
        self.connection = db.connect(":memory:")
        db.init_db(self.connection)

        # Insert sample airports
        self.connection.executemany(
            "INSERT INTO airports (name,code) VALUES (?,?);",
            [
                ("A", "AAA"),
                ("B", "BBB"),
                ("C", "CCC"),
                ("D", "DDD"),
                ("E", "EEE"),
                ("F", "FFF")
            ],
        )

        #Insert routes
        self.connection.executemany(
            """INSERT INTO routes(origin_airport_id, destination_airport_id, distance_km)
            SELECT origin.id, destination.id, ?
            FROM airports AS origin
            JOIN airports AS destination
            WHERE origin.code = ? AND destination.code = ?;""",
            [
                (5, "AAA", "BBB"),
                (3, "AAA", "CCC"),
                (20, "AAA", "EEE"),
                (2, "BBB", "CCC"),
                (4, "BBB", "DDD"),
                (7, "CCC", "DDD"),
                (5, "DDD", "EEE"),
            ],
        )

        self.connection.commit()

    def tearDown(self):
        """#Close connection"""
        self.connection.close()
    
    def test_every_airport_has_a_key(self):
        """#Test function: Tests if every airport in the table has a key in the dictionary created by using db.load_graph"""

        graph = db.load_graph(self.connection)

        cursor = self.connection.execute("SELECT code from airports;")

        set1 = set()

        for row in cursor.fetchall():
            set1.add(row[0])

        set2 = set(graph.keys())

        self.assertEqual(set1, set2)
        #Check same number of airports
        self.assertEqual(len(set1), 6)

    def test_bidirectional(self):
        """#Test function: Tests if routes are inserted 2 way into the dictionary created by using db.load_graph"""

        graph = db.load_graph(self.connection)

        #Checking if the dictionary is saving bidirectional routes

        self.assertIn(("DDD", 4), graph["BBB"])
        self.assertIn(("BBB", 4), graph["DDD"])

        self.assertIn(("EEE", 20), graph["AAA"])
        self.assertIn(("AAA", 20), graph["EEE"])

        #Check number of total routes (7 * 2 = 14)
        self.assertEqual(sum(len(neighbors) for neighbors in graph.values()), 14)

    def test_isolated(self):
        """#Test function: Tests if isolated airports are being added to the dictionary with an empty list [] as their value when created using db.load_graph"""

        graph = db.load_graph(self.connection)

        #Airport F has no connecting routes so graph["F"] should be empty
        self.assertEqual(graph["FFF"], [])

    def test_foreign_keys_on(self):
        """#Test function: Tests if foreign keys are actually turned on"""

        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(
            """INSERT INTO routes (origin_airport_id, destination_airport_id, distance_km)
            VALUES (?, ?, ?);""",
            (999, 1, 5),
            )

    def test_run_dijkstra(self):
        """#Test function: Tests if dijkstra is implemented correctly using our graph"""

        graph = db.load_graph(self.connection)

        self.assertEqual(dijkstra("AAA", "EEE", graph), (14, ["AAA", "BBB", "DDD", "EEE"]))