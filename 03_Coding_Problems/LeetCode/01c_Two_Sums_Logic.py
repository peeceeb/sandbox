class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        result=[]
        i=0
        
        for i in range(0,len(nums)-1):
            j=i+1
            while j<len(nums):
                if nums[i]+nums[j]==target:
                    result=[i,j]
                    return result
                    break
                j=j+1
            i=i+1
        
nums=[2,7,11,15]
target=18
solution1=Solution()
print(solution1.twoSum(nums,target))        