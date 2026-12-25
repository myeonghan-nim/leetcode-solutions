class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        # k번째 사람이 마지막 표를 살 때까지, 앞에 선 사람은 많아야 tickets[k]장을 사고 뒤에 선 사람은 한 바퀴 덜 돌아 많아야 tickets[k] - 1장을 산다
        # 시간 복잡도: O(n)
        seconds = 0
        for i, ticket in enumerate(tickets):
            limit = tickets[k] if i <= k else tickets[k] - 1
            seconds += min(ticket, limit)
        return seconds
