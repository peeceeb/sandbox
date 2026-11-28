

class Solution(Exception):
    def isPalindrome(self, x: int) -> bool:
        value=str(x)
        i=0
        j=len(value)-1
        

        while i<=j:
            try:
                if value[i]==value[j]:
                    i=i+1
                    j=j-1
                elif value[i]!=value[j]:
                    return False

            except:
                print("Invalid String",Exception)
        return True
        


            

x=123
print("x:",x)
Ans=Solution()

result=Ans.isPalindrome(x)
print(result)