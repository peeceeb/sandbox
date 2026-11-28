class Solution:

    def isAnagram(self, s: str, t: str):

        lookup_s=set()
        lookup_t=set()
        if len(s)!=len(t):
            return False
        else:
            for char1 in s:
                if char1 not in lookup_s:
                 lookup_s.add(char1)
            print(lookup_s)
            for char2 in t:
                if char2 not in lookup_t:
                    lookup_t.add(char2)
            print(lookup_t)

        if lookup_t==lookup_s:
            return True
        else:
            return False


        


s="anagram"
t="nagaram"
solution=Solution()
Final_Result=solution.isAnagram(s,t)
print(Final_Result)

print(f"This is solution built by Prasanna. However it fails in few edge cases")
print(f"s=['aacc'],t=['ccac']")