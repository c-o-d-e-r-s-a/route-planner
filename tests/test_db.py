from planner import db
import unittest

#Run python3 -m unittest -v from linux terminal

class TestDB(unittest.TestCase):

    #Runs automatically before each test method, create test airport network
    def setUp(self):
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

    #Close connection

    def tearDown(self):
        self.connection.close()

    #Test funcction
    
    def test_load_graph_bidirectional_and_isolated(self):

        graph = db.load_graph(self.connection)

        #Airport F has no connecting routes so graph["F"] should be empty
        self.assertEqual(graph["FFF"], [])

        #Checking if the dictionary is saving bidirectional routes

        self.assertIn(("DDD", 4), graph["BBB"])
        self.assertIn(("BBB", 4), graph["DDD"])

        self.assertIn(("EEE", 20), graph["AAA"])
        self.assertIn(("AAA", 20), graph["EEE"])