class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq={}
        for num in nums:
            if num not in freq:
                freq[num]=0
            freq[num]+=1

        print(freq)

        for key,val in freq.items():
            if val==1:
                return key

nums=[4,1,2,1,2]
solution=Solution()
print(solution.singleNumber(nums))