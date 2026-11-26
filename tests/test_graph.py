import unittest

def dijkstra(start:str, end:str, graph:dict):
    #Dijkstra Implementation
    

class TestGraphNodes(unittest.TestCase):

    #Runs automatically before each test method
    def setUp(self):
        self.mydict = {
            "A" : [("B",5), ("C",3), ("E",20)],
            "B" : [("A",5), ("C",2), ("D",4)], 
            "C" : [("A",3), ("B",2), ("D",7)], 
            "D" : [("B", 4), ("C", 7), ("E", 5)]
            "E" : [("D", 5), ("A", 20)],
            "F" : []
        }

    def test_same_nodes(self):
        self.assertEqual(dijkstra("A","A",mydict), 0)
    
#This line is important so that python does not confuse if we import this file somewhere else
if __name__ == "__main__":
    unittest.main()


