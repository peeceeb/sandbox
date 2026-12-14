class Solution:
   
    def removeDuplicates(self, nums: list[int]) -> list:
        pos=0
        while pos < len(nums)-1:
            if nums[pos]==nums[pos+1]:
                nums.remove(nums[pos])
            else:
                pos+=1
        return nums



nums=[1,1,2,2,3,3,4,5,5,11,12,12]

solution=Solution()
print(solution.removeDuplicates(nums))
