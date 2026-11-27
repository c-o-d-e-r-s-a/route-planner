import heapq

def dijkstra(start:str, end:str, graph:dict):
    #Dijkstra Implementation

    if start not in graph and end not in graph:
        raise UnknownCity(3, start = start, end = end)
    elif start not in graph:
        raise UnknownCity(1, start = start)
    elif end not in graph:
        raise UnknownCity(2, end = end)
    else:
        pass

    if start == end:
        return 0, [start]

    if graph[start] == [] or graph[end] == []:
        raise NoPath(f"No path between {start} and {end}")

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
        raise NoPath(f"No path between {start} and {end}")

    #Constucting the path 
    path = [end]
    current = end

    while current != start:
        path.append(parents[current])
        current = parents[current]

    path.reverse()

    #Returning the distance to target and the path
    return distances[end], path

class CLIInputError(Exception):
    pass

class UnknownCity(CLIInputError):
    def __init__ (self, code: int, start: str = None, end: str = None):
        self.code = code
        if code == 1:
            self.error = f"Unknown Origin City: {start}"
        elif code == 2:
            self.error = f"Unknown Destination City: {end}"
        elif code == 3:
            self.error = f"Unknown Origin and Destination Cities: {start}, {end}"
        else:
            raise ValueError("Invalid UnknownCity Code")
        
        super().__init__(self.error)

class NoPath(CLIInputError):
    pass