class Solution:
    def reverseString(self, s: list[str]) -> list[str]:
        start=0
        end=len(s)-1

        while start < end:
            s[start], s[end] = s[end], s[start]
            start += 1
            end -= 1
        return s

s=["h","e","l","l","o"]
solution=Solution()
result=solution.reverseString(s)
print(result)