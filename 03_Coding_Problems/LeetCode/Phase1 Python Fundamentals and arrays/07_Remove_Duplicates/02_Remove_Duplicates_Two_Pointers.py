class Solution:

    def removeDuplicates(self, nums: list[int]) -> int:
        pos = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                nums[pos] = nums[i]
                pos += 1

        return pos


nums = [1,1,2,2,3,3,4,5,5,11,12,12]

solution = Solution()
k = solution.removeDuplicates(nums)

print(k)
print(nums[:k])