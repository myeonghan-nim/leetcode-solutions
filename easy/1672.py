class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        # 고객마다 모든 은행의 잔액을 합친 뒤 그중 가장 큰 값을 고른다
        # 시간 복잡도: O(m * n)
        return max(sum(account) for account in accounts)
