class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = {
                    ')': '(',
                    ']': '[',
                    '}': '{'
                    }
      
        stack = []
        for char in s:
            if char in "([{":
                stack.append(char)
            else:
                top = stack.pop()
                if top != bracket_map[char]:
                    return False
        if len(stack)==0:
            return True
        else: 
            return False
   
s = "{[(})]"

solution=Solution()
print(solution.isValid(s))