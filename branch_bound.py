
class Item():
    def __init__(self, weight: int, value: int):
        self.weight = weight
        self.value = value

class Node():    
    def __init__(self, id, child):
        self.id = id
        self.currentWeight = 0
        self.currentValue = 0
        if isinstance(child, list):
            self.child = child
        else:
            self.child = [child]
        self.itemList: list[Item] = []
    
    def add(self,child):
        if isinstance(child, list):
            self.child = self.child + child
        else:
            self.child.append(child)
    def defineList(self, item):
            self.itemList = item
            self.evaluateState()

    def evaluateState(self):
        sumValue = 0
        sumWeight = 0
        for item in self.itemList:
            sumValue += item.value
            sumWeight += item.weight
        
        self.currentValue = sumValue
        self.currentWeight = sumWeight
        
        
bestValue = 0
bestSolution = []

def branch_bound(capcity: int, itemList: list[Item], index, node: Node, depth: int):
    global bestSolution, bestValue
    
    if index == len(itemList):
        return

    if node.currentWeight > capcity: 
        return
    
    if node.currentValue > bestValue:
        bestValue = node.currentValue
        bestSolution = node.itemList
        
    maxPossible = node.currentValue
    remainingWeight = capcity - node.currentWeight
    
    for i in range(index, len(itemList)):
        if itemList[i].weight <= remainingWeight:
            maxPossible += itemList[i].value
            remainingWeight -= itemList[i].weight
        
    if maxPossible <= bestValue:
        return
    
    id = "t" + str(depth)
    nextNode = Node(id, [])
    newList = node.itemList + [itemList[index]]
    nextNode.defineList(newList)
    node.add(nextNode)
    branch_bound(capcity, itemList, index + 1, nextNode, depth + 1)


    id = "s" + str(depth)
    skipNode = Node(id, [])
    skipnewList = node.itemList
    skipNode.defineList(skipnewList)
    node.add(skipNode)    
    branch_bound(capcity, itemList, index + 1, skipNode, depth + 1)
    
        

root = Node("root", [])
backpackCapcity = 5
item1 = Item(10,2)
item2 = Item(7,3) 
item3 = Item(5,4) 
item4 = Item(8,3) 
itemsList = [item1, item2, item3, item4]

branch_bound(backpackCapcity, itemsList, 0, root, 0)


print("Best value:", bestValue)
print("Best items:")
for i in bestSolution:
    print(f"weight={i.weight}, value={i.value}")