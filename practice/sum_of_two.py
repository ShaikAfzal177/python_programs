def sum_of_two(nums, target):
    for i in range(len(nums)):
        n=target-nums[i]
        if n in nums[i+1:]:
            print(i, nums.index(n,i+1))

nums=[1,3,5,7,9,11]
target=8
sum_of_two(nums,target)