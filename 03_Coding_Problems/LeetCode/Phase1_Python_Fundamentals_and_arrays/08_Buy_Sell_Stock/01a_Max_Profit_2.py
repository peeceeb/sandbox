class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        Buy=min(prices)
        Buy_index = prices.index(Buy)
        print("Buy", Buy)
       
        Sell=0
        Sell=max(prices[Buy_index:])
        print("Sell",Sell)
        
        if Sell>Buy:
            return Sell-Buy
        else:
            return 0
         
prices=[1000,1023,1021]
solution=Solution()
print(solution.maxProfit(prices))