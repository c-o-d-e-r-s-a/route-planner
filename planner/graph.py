import heapq

class GraphError(Exception):
    """Base exception for errors raised by graph routing operations."""
    pass

class UnknownCityError(GraphError):

    """Raised when one or both requested cities do not exist in the graph."""

    def __init__ (self, origin: str = None, destination: str = None):

        self.origin = origin
        self.destination = destination

        if origin and destination:
            message = f"Unknown origin and destination cities: {origin}, {destination}"
        elif origin:
            message = f"Unknown origin city: {origin}"
        elif destination:
            message = f"Unknown destination city: {destination}"
        else:
            message = "Unknown city"

        super().__init__(message)

class NoPathError(GraphError):
    """Raised when valid origin and destination cities have no connecting path."""
    pass

def dijkstra(start:str, end:str, graph:dict):

    """Find the shortest path and total distance between two cities.

    Assumptions:
        - Every airport/city in the network appears as a key in `graph`.
        - All edge weights are non-negative numbers.
        - `graph` maps each city to a list of `(neighbor, weight)` tuples.
    """

    if start not in graph and end not in graph:
        raise UnknownCityError(origin=start, destination=end)
    elif start not in graph:
        raise UnknownCityError(origin=start)
    elif end not in graph:
        raise UnknownCityError(destination=end)

    if start == end:
        return 0, [start]

    distances = {}
    parents = {}
    
    for key in graph:
        distances[key] = float('inf')
        parents[key] = None

    distances[start] = 0

    visited = set()

    priority_queue = [(0,start)]

    while priority_queue:

        current_distance, current_airport = heapq.heappop(priority_queue)

        if current_airport in visited:
            continue

        visited.add(current_airport)

        if current_airport == end:
            break

        for (neighbor, weight) in graph[current_airport]:

            if neighbor not in visited:

                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    parents[neighbor] = current_airport
                    heapq.heappush(priority_queue, (new_distance, neighbor))

    if distances[end] == float('inf'):
        raise NoPathError(f"No path between {start} and {end}")

    #Constucting the path 
    path = [end]
    current = end

    while current != start:
        path.append(parents[current])
        current = parents[current]

    path.reverse()

    #Returning the distance to target and the path
    return distances[end], path