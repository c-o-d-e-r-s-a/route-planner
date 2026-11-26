class CLIInputError(Exception):
    pass

class UnknownCity(CLIInputError):
    def __init__ (self, code: int):
        self.code = code
        if code == 1:
            error = "origin_unknown"
        elif code == 2:
            error = "destination_unknown"
        elif code == 3:
            error = "both_unknown"
        else:
            raise ValueError("Invalid UnknownCity Code")
        
        super().__init__(self.error)

class NoPath(CLIInputError):
    pass

def dijkstra(start:str, end:str, graph:dict):