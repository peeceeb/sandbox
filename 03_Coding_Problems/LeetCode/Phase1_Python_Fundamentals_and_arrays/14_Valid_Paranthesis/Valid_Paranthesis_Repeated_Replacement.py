class Solution:
    def isValid(self, s: str) -> bool:

        while "()" in s or "{}" in s or "[]" in s:
            s = s.replace("()", "")
            s = s.replace("{}", "")
            s = s.replace("[]", "")

        return s == ""

s = "{[(})]"

solution=Solution()
print(solution.isValid(s))