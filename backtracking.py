import random
import numpy as np

def cordInBound(cord,mat):
     return 0 <= cord[0] < mat.shape[0] and 0 <= cord[1] < mat.shape[1]

def isMarked(markedList, cord):
    
    for marked in markedList:
        if marked[0] == cord[0] and marked[1] == cord[1]:
            return True
    return False

def checkValidStep(cord,mat, markedList):
    # next cord 
    if isMarked(markedList, cord):
        return False
        
    elif not cordInBound(cord,mat):
        return False
        
    elif mat[cord[0],cord[1]] == 1:
        return False
    
    return True

def maze_backtracking(mat, index, sol, markedList):
    
    markedList.append(index)

    #found solution
    if index == sol:
        return True

    # possible directions
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    for dx, dy in directions:
        next_cord = [index[0]+dx, index[1]+dy]
        if checkValidStep(next_cord, mat, markedList):
            if maze_backtracking(mat, next_cord, sol, markedList):
                return True

    markedList.pop()
    return False
  
    

def getRandomCords(max,count):

    arr = []
    while len(arr) < count:
        x = random.randint(0,max-1)
        y = random.randint(0,max-1)
        if x != 0 and y != 0:
            arr.append([x,y])
            
    return arr

def main():
    mat = np.zeros((5,5))
    opstCords = getRandomCords(5,5)
    print(f"opst cord:{opstCords}")
    for row in range(mat.shape[0]):
        for coll in range(mat.shape[1]):
            for cord in opstCords:
               if cord[0] == row and cord[1] == coll:
                 mat[row,coll] = 1
    
    for row in mat: 
        print(row)
    start = [0,0]
    sol = [4,4]
    markedList = []
    if maze_backtracking(mat, start, sol, markedList):
        print("Path found:", markedList)
    else:
        print("No path found")


if __name__ == "__main__":
    main()
