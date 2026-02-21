def AdditionToTarget(arr, target):
    for i in range(0,len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i] + arr[j] == target:
                return i, j
    return -1

arr = [5,3,-5,7,-9,6]
target = 0

print(AdditionToTarget(arr,target))