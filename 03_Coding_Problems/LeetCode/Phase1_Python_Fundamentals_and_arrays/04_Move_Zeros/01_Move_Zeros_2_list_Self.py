class Solution:
    def moveZeroes(self, nums: list[int]) -> list:
        output = []
        temp = []

        for num in nums:
            if num != 0:
                output.append(num)
            else:
                temp.append(num)

        return output + temp


nums = [0, 1, 0, 3, 12]
solution = Solution()
print(solution.moveZeroes(nums))