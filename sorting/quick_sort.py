
def quick_sort(arr):
    if len(arr) <=0 :
        return arr

    pivot = arr[0]
    left = []
    right = []
    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [93,54,31,21,2,4,6,3,53,12,74,94]

print(quick_sort(arr))
