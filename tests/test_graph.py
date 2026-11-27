from planner.graph import dijkstra, UnknownCity, NoPath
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
        self.assertEqual(dijkstra("A","A",self.neighbors), (0, ["A"]))

    #When multiple valid shortest paths share the exact same minimum cost, we assert the distance separately from the path using self.assertIn()
    def test_distance_tie(self):
        distance, path = dijkstra("A", "E", self.neighbors)
        valid_paths = [["A","B","D","E"], ["A", "C", "B", "D", "E"]]
        self.assertEqual(distance, 14)
        self.assertIn(path, valid_paths)

    #To test code that is supposed to raise an exception, wrap the call inside a with self.assertRaises(...) as context: block:
    def test_destination_missing(self):

        with self.assertRaises(UnknownCity) as context:
            dijkstra("A","L",self.neighbors)
        
        self.assertEqual(context.exception.code, 2)
        self.assertEqual(str(context.exception), "Unknown Destination City: L")

    def test_origin_missing(self):

        with self.assertRaises(UnknownCity) as context:
            dijkstra("L","C",self.neighbors)
        
        self.assertEqual(context.exception.code, 1)
        self.assertEqual(str(context.exception), "Unknown Origin City: L")

    def test_both_missing(self):

        with self.assertRaises(UnknownCity) as context:
            dijkstra("H","X",self.neighbors)
        
        self.assertEqual(context.exception.code, 3)
        self.assertEqual(str(context.exception), "Unknown Origin and Destination Cities: H, X")

    def test_no_path(self):

        with self.assertRaises(NoPath) as context:
            dijkstra("A", "F", self.neighbors)

        self.assertEqual(str(context.exception), "No path between A and F")

        with self.assertRaises(NoPath) as context:
            dijkstra("F", "C", self.neighbors)
        
        self.assertEqual(str(context.exception), "No path between F and C")
    
    def test_direct_edge(self):
        self.assertEqual(dijkstra("A", "B", self.neighbors), (5,["A", "B"]))
        self.assertEqual(dijkstra("A", "C", self.neighbors), (3, ["A", "C"]))
    
#This line is important so that python does not get confused and 
#start the unit tests if we import this file somewhere else

if __name__ == "__main__":
    unittest.main()


