 

def binary_search_iter(arr,target):
    low, high = 0, len(arr)-1
    found = False
    while low <= high:
        mid  = (low+high) // 2
        if target == arr[mid]:
            found = True
            break
        elif target > arr[mid]:
            low = mid + 1
        else:
            high = mid -1
    if found:
        print("found")
    

arr = [20,34,65,77,79,83,92,340]
binary_search_iter(arr,7)