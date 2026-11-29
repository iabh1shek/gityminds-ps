# stock buy & sell problem  
class Solution : 
    def maxProfit(self, stockprice: list[int]) -> int : 
        n = len(stockprice)  


        # BRUTE FORCE SOLUTION   
        # maxProfit = 0 
        # for i in range(n) : 
        #     profit =0 
        #     for j in range(i+1, n) : 
        #         if stockprice[j] > stockprice[i] : 
        #             profit = stockprice[j] - stockprice[i] 
        #         maxProfit = max(maxProfit, profit)  
        # return maxProfit 


        # OPTIMAL SOLUTION  
         


obj = Solution() 
ans = obj.maxProfit([7,1,5,3,6,4])  
print(ans) 
