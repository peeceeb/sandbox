class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i=0
        j=len(nums)-1

        while i<=j:
            if nums[i]==val:
                nums.remove(val)
            i+=1

            if nums[j]==val:
                nums.remove(val)
            j-=1
        return len(nums)

nums=[0,1,2,2,3,0,4,2]
val=2
solution=Solution()
print("Final Length",solution.removeElement(nums,val))