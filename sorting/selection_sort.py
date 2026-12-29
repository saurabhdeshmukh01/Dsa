def insertion_sort(arr):
    for i in range(len(arr)-2):
        min = i
        for j in range(i+1,len(arr)):
            if arr[j] < arr[min]:
                min = j
        if min != i:
            arr[min], arr[i] = arr[i],arr[min]

    return arr

arr = [33,42,64,23,52,84,27,12,56]
print(insertion_sort(arr))