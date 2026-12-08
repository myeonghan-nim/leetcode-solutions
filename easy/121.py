class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 왼쪽부터 지금까지의 최저가를 기억해 두고, 매일 그날 팔았을 때의 이익으로 최대 이익을 갱신한다
        # 시간 복잡도: O(n)
        min_price = prices[0]
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit
