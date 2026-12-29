class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        # 5를 더한 뒤 일의 자리를 버리면 5 이상은 올리고 4 이하는 내리는 10 단위 반올림이 된다
        # 시간 복잡도: O(1)
        return 100 - (purchaseAmount + 5) // 10 * 10
