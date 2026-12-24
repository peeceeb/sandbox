class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        for num in range(len(nums) + 1):
            if num not in nums:
                return num

        raise ValueError("nums must contain distinct values from 0 to len(nums)")
        
nums=[0,2,4,5,6,7,9]
solution=Solution()
print(solution.missingNumber(nums))