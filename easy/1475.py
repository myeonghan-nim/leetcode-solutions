class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        # 아직 할인받지 못한 물건의 위치를 스택에 쌓아 두고, 그 가격 이하인 물건이 나오면 꺼내면서 그 값만큼 깎는다
        # 시간 복잡도: O(n)
        waiting = []
        for i, price in enumerate(prices):
            while waiting and prices[waiting[-1]] >= price:
                prices[waiting.pop()] -= price
            waiting.append(i)
        return prices
