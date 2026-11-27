from planner.graph import dijkstra, UnknownCity, NoPath
import unittest

#unittest helps you automate checking small, individual parts ("units") of your code—like functions, 
#methods, or custom classes to verify they behave as expected
#Run python3 -m unittest -v from linux terminal

class TestGraphNodes(unittest.TestCase):

    #Runs automatically before each test method
    def setUp(self):
        self.mydict = {
            "A" : [("B",5), ("C",3), ("E",20)],
            "B" : [("A",5), ("C",2), ("D",4)], 
            "C" : [("A",3), ("B",2), ("D",7)], 
            "D" : [("B", 4), ("C", 7), ("E", 5)],
            "E" : [("D", 5), ("A", 20)],
            "F" : []
        }

    def test_same_nodes(self):
        self.assertEqual(dijkstra("A","A",self.mydict), (0, ["A"]))
    
#This line is important so that python does not get confused and 
#start the unit tests if we import this file somewhere else

if __name__ == "__main__":
    unittest.main()


