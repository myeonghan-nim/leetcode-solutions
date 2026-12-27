class Solution:
    def fillCups(self, amount: List[int]) -> int:
        # 가장 많은 종류가 나머지 둘의 합 이상이면 그 종류의 잔 수만큼 걸린다. 아니면 매초 서로 다른 두 잔을 채워 갈 수 있어 전체 잔 수의 절반(올림)이면 된다
        # 시간 복잡도: O(1)
        return max(max(amount), (sum(amount) + 1) // 2)
