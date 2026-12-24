class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i=0
        while i <= len(nums)-1:
            if nums[i]==val:
                nums.pop(nums[i])
                continue
            i+=1
        return len(nums)


nums=[0,1,2,2,3,0,4,2]
val=2
solution=Solution()
print(solution.removeElement(nums,val))