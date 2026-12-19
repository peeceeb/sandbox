class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        for num in nums:
            if num not in freq:
                freq[num]=0
            freq[num]+=1
        
        max_frequency = max(freq.values())

        for key,val in freq.items():
            if val == max_frequency:
                return key


nums=[3,2,3]
solution=Solution()
print(solution.majorityElement(nums))