def linear_search(arr,tar):
    found = False
    cnt = 0
    for i in range(len(arr)):
        cnt += 1
        if arr[i] == tar:
            found = True
            break
    if found:
        print(f"{tar} is present in array at {cnt - 1} index")
    else:
        print(f"{tar} is no present in array")

arr = [ 23,43,67,53,75,59,63]
tar = 63

linear_search(arr,tar)