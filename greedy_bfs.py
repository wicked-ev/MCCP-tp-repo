

class Node():
    def __init__(self, id, cost: int, childNodes: list) -> None:
        self.id = id
        self.cost = cost
        self.childNodes = childNodes

class PrioNodeQuee():
    def __init__(self, intialNodes: list[Node]) -> None:
        self.queue = intialNodes 
        
    def add(self,node:Node):
        if self.queue:
            inserted = False
            for i in range(len(self.queue)):
                if node.cost < self.queue[i].cost:
                    self.queue.insert(i, node)
                    inserted = True
            if not inserted:
                self.queue.append(node)
        else:
           self.queue.append(node)
           
    def pop(self):
        return self.queue.pop()


def greedy_bfs(start: Node, goal: Node):
    openQueue = PrioNodeQuee([start]) 
    closedQueue = set()
    
    parent = {start.id: None}
    
    while openQueue.queue:
        node = openQueue.pop()

        if node.id == goal.id:
            path = []
            cur = node.id
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return list(reversed(path))
        
        closedQueue.add(node.id)
            
        for child in node.childNodes:
            if child.id not in closedQueue:
                if child not in openQueue:
                    parent[child.id] = node.id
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

path = greedy_bfs(start, goal)
print(path)