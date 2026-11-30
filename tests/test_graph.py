from planner.graph import dijkstra, UnknownCityError, NoPathError
import unittest

#unittest helps you automate checking small, individual parts ("units") of your code—like functions, 
#methods, or custom classes to verify they behave as expected
#Run python3 -m unittest -v from linux terminal

class TestGraphNodes(unittest.TestCase):

    #Runs automatically before each test method
    def setUp(self):
        self.neighbors = {
            "A" : [("B",5), ("C",3), ("E",20)],
            "B" : [("A",5), ("C",2), ("D",4)], 
            "C" : [("A",3), ("B",2), ("D",7)], 
            "D" : [("B", 4), ("C", 7), ("E", 5)],
            "E" : [("D", 5), ("A", 20)],
            "F" : []
        }

    def test_same_nodes(self):
        self.assertEqual(dijkstra("A", "A", self.neighbors), (0, ["A"]))

    def test_direct_edge_no_tie(self):
        # Direct A -> C (3) beats A -> B -> C (7)
        self.assertEqual(dijkstra("A", "C", self.neighbors), (3, ["A", "C"]))

    def test_tie_keeps_first_discovered_path(self):
        # A -> B (5) ties with A -> C -> B (3 + 2 = 5); keeps direct A -> B
        self.assertEqual(dijkstra("A", "B", self.neighbors), (5, ["A", "B"]))

    def test_multihop_beats_direct_no_tie(self):
        # C -> B -> D (2 + 4 = 6) beats direct C -> D (7)
        self.assertEqual(dijkstra("C", "D", self.neighbors), (6, ["C", "B", "D"]))

    def test_reverse_direction(self):
        distance, path = dijkstra("E", "A", self.neighbors)
        self.assertEqual(distance, 14)
        self.assertIn(path, [["E", "D", "B", "A"], ["E", "D", "B", "C", "A"]])

    def test_origin_missing(self):
        with self.assertRaises(UnknownCityError) as context:
            dijkstra("Z", "A", self.neighbors)
        self.assertEqual(context.exception.origin, "Z")
        self.assertIsNone(context.exception.destination)

    def test_destination_missing(self):
        with self.assertRaises(UnknownCityError) as context:
            dijkstra("A", "L", self.neighbors)
        self.assertIsNone(context.exception.origin)
        self.assertEqual(context.exception.destination, "L")

    def test_both_cities_missing(self):
        with self.assertRaises(UnknownCityError) as context:
            dijkstra("Z", "L", self.neighbors)
        self.assertEqual(context.exception.origin, "Z")
        self.assertEqual(context.exception.destination, "L")

    def test_same_unknown_city_raises_not_zero(self):
        with self.assertRaises(UnknownCityError) as context:
            dijkstra("L", "L", self.neighbors)
        self.assertEqual(context.exception.origin, "L")
        self.assertEqual(context.exception.destination, "L")

    def test_no_path(self):

        with self.assertRaises(NoPathError) as context:
            dijkstra("A", "F", self.neighbors)

        self.assertEqual(str(context.exception), "No path between A and F")

        with self.assertRaises(NoPathError) as context:
            dijkstra("F", "C", self.neighbors)
        
        self.assertEqual(str(context.exception), "No path between F and C")
    
#This line is important so that python does not get confused and 
#start the unit tests if we import this file somewhere else

if __name__ == "__main__":
    unittest.main()


