"""
This solution uses Boyer-Moore Voting Algorithm
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1

        return candidate


nums = [3, 2, 3]
solution = Solution()
print(solution.majorityElement(nums))   