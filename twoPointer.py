def AdditionToTarget(arr, target):
    if not arr:
        return -1
    arr = sorted(arr)
    leftPointer = 0
    rightPointer = len(arr)-1


    while leftPointer < rightPointer:
        result = arr[leftPointer] + arr[rightPointer]

        if result == target:
            return leftPointer, rightPointer
        elif result > target:
            rightPointer -=1        
        elif result < target:
            leftPointer += 1
    return -1

arr = [5,3,-5,7,-9,6] 
target = 0

print(AdditionToTarget(arr,target))