def binary_search(nums,target):
    left, right=0, len(nums)-1
    while left <=right:
        mid=left+right//2
        if nums[mid]==target:
            return mid
        elif nums[mid]>target:
            right=mid-1
        else:
            left=mid+1

nums=[1,3,5,7,9,11]
target=5
a=binary_search(nums, target)
print(a)