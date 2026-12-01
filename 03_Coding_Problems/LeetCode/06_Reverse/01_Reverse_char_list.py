class Solution:
    def reverseString(self, s: list[str]) -> list[str]:
        o=[]
        for i in range(len(s)):
            o+=s.pop()
        return o

s=["h","e","l","l","o"]
solution=Solution()
result=solution.reverseString(s)
print(result)