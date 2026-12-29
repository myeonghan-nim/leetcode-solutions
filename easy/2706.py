class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        # 가장 싼 두 개를 사는 것이 돈을 가장 많이 남긴다. 그 둘도 살 수 없으면 money를 그대로 돌려준다
        # 시간 복잡도: O(n)
        cost = sum(nsmallest(2, prices))
        return money - cost if cost <= money else money
