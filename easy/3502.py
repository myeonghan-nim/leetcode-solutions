class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        # 앞쪽 사람과 한 번 바꾸면 그 뒤로는 공짜로 갈 수 있다. 그래서 i번 자리의 답은 0번부터 i번까지의 비용 중 가장 작은 값이다
        # 시간 복잡도: O(n)
        answer = []
        cheapest = inf
        for price in cost:
            cheapest = min(cheapest, price)
            answer.append(cheapest)
        return answer
