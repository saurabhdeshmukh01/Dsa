
def bubble_sort(arr):

    n = len(arr)
    
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        print(arr)
        if not swapped:
            print(i)
            break
    return arr

arr = [5,3,2,6,8,1,4]

print(bubble_sort(arr))

