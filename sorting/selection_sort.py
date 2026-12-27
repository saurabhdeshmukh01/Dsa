def selection(arr):
    n = len(arr)
    for i in range(n-1):
        minv = i
        for j in range(i+1,n):
            if arr[j] < arr[minv]:
                minv = j
        arr[i], arr[minv] = arr[minv], arr[i]
        print(arr)
    #print(arr)

arr = [5,3,2,6,8,1,4]
selection(arr)