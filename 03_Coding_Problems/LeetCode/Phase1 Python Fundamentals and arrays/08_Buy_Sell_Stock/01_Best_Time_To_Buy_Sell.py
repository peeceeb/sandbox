class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        Buy=0
        Sell=0
        i=0
        j=len(prices)-1

        while i<j:
            if len(prices)==2 and prices[i]>prices[j]:
                return 0
            if prices[i]==min(prices):
                Buy=prices[i]
                if prices[j]==max(prices[i+1:]):
                   Sell=prices[j]
                break
            else:    
                i+=1
                
                if prices[j]==max(prices[i:]):
                    Sell=prices[j]
                    break
                else:
                    j-=1
                
        print("Buy",Buy)
        print("Sell",Sell)

        if Sell>Buy:
            return Sell-Buy
        else:
            return 0

prices=[1,4,2]
solution=Solution()
print(solution.maxProfit(prices))



