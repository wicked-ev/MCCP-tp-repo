

class Node():
    def __init__(self, id, h, childNodes=None):
        self.id = id

        self.h = h
        self.g = float('inf')
        self.f = float('inf')
        
        self.childNodes = childNodes or []

        
class PrioNodeQueue():
    def __init__(self, initial=None):
        self.queue = initial or []

    def add(self, node):
        self.queue.append(node)
        self.queue.sort(key=lambda n: n.f)

    def pop(self):
        return self.queue.pop(0)

    def __contains__(self, node):
        return node in self.queue

        

def a_star(start: Node, goal: Node):
    openQueue = PrioNodeQueue([start])
    closed = set()
    parent = {start.id: None}

    start.g = 0
    start.f = start.h

    while openQueue.queue:
        node = openQueue.pop()

        if node.id == goal.id:

            path = []
            cur = node.id
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return list(reversed(path))

        closed.add(node.id)

        for child in node.childNodes:
            if child.id in closed:
                continue

            tentative_g = node.g + 1

            if tentative_g < child.g:
                parent[child.id] = node.id
                child.g = tentative_g
                child.f = child.g + child.h

                if child not in openQueue:
                    openQueue.add(child)

    return None


goal = Node("g", 0, [])
f = Node("f", 17, [goal])
h = Node("h", 10, [goal])
e = Node("e", 19, [h])
c = Node("c", 25, [f,e])
d = Node("d", 35, [f])
b = Node("b", 32, [e])
start = Node("a", 40, [d,c,b])

path = a_star(start, goal)
print(path)
