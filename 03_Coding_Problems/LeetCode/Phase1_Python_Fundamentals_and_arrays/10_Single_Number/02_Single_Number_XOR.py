"""
XOR has three important properties:
1. a ^ a = 0 — same numbers cancel each other.
2. a ^ 0 = a — XOR with zero keeps the number unchanged.
3. XOR is independent of order.
"""



class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0

        for num in nums:
            result ^= num

        return result


nums = [4, 1, 2, 1, 2]

solution = Solution()
print(solution.singleNumber(nums))  # 4