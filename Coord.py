class Coord:
    def __init__(self, x : int, y : int):
        self.x : int = x
        self.y : int = y

    def __repr__(self):
        return f"Coord({self.x}, {self.y})"

    def __eq__(self, other : object):
        if not isinstance(other, Coord):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __add__(self, other : Coord):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other : Coord):
        return Coord(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar : int):
        return Coord(self.x * scalar, self.y * scalar)

    def __hash__(self):
        return self.x * 1000 + self.y

    def __lt__(self, other):
        if self.y == other.y:
            return self.x < other.x
        else:
            return self.y < other.y

    def man_dist(self, other : Coord):
        return abs(self.x - other.x) + abs(self.y - other.y)

    def valid(self, map : list[str]) -> bool:
        return 0 <= self.x < len(map[0]) and 0 <= self.y < len(map)

    def char_at(self, map : list[str]):
        if self.valid(map):
            return map[self.y][self.x]
        else:
            return ""