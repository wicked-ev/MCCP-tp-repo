
from random import randrange

def divide_and_conquer_search(my_list,low,high,elem):
    
    print("phase----------")
    print(f"start: {low}")
    print(f"end:   {high}")
    
    if high >= low:
          mid = (high + low) // 2
          if my_list[mid] == elem:
             return mid
          elif my_list[mid] > elem:
             return divide_and_conquer_search(my_list, low, mid - 1, elem)
          else:
             return divide_and_conquer_search(my_list, mid + 1, high, elem)
    else:
        return -1

    
def main():
    MAX = 500
    start = randrange(500)
    end = randrange(start,MAX)
    x = randrange(start,end)
    arr = []
    for i in range(start, end + 1):
        arr.append(i)
    
    print(f"arr size: {len(arr)}")
    print(f"start: {start}, end: {end}")
    print(f"taget: {x}")
    isFound = divide_and_conquer_search(arr, 0, len(arr) - 1, x)
    if isFound: 
        print("is found")
    else: 
        print("not found")

if __name__ == "__main__":
    main()