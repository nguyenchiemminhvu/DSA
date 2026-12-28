class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        res = 0
        
        min_need = min(need1, need2)
        res += min(costBoth, (cost1 + cost2)) * min_need
        res += min(costBoth, cost1) * (need1 - min_need)
        res += min(costBoth, cost2) * (need2 - min_need)
        
        return res