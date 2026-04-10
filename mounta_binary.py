n,target = map(int,input().split())
nums = list(map(int,input().split()))
def peak_find(nums):
    left,right = 0,len(nums)-1
    while left<right:
        mid = (left+right)//2
        if nums[mid]<nums[mid+1]:
            left = mid+1
        else:
            right = mid
    if left == right:
        peak = left
    return peak
def binary_findleft(target,nums,peak):
    left,right=0,peak
    while left<=right:
        mid = (left+right)//2
        if nums[mid] < target:
            left = mid+1
        elif nums[mid] > target:
            right = mid-1
        elif nums[mid] == target:
            return mid
    return -1
def binary_findright(target,nums,peak):
    left,right=peak,len(nums)-1
    while left<=right:
        mid = (left+right)//2
        if nums[mid] < target:
            right = mid-1
        elif nums[mid] > target:
            left = mid+1
        elif nums[mid] == target:
            return mid
    return -1
peak = peak_find(nums)
result = binary_findleft(target,nums,peak)
if result== -1:
    result=binary_findright(target,nums,peak)
print(result)
