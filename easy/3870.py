class Solution:
    def countCommas(self, n: int) -> int:
        # 1,000 이상인 수는 쉼표가 하나, 1,000,000 이상인 수는 하나 더 붙는 식이므로, 경계값마다 그 이상인 수의 개수를 더한다
        # 시간 복잡도: O(log n)
        total = 0
        threshold = 1000

        while threshold <= n:
            total += n - threshold + 1
            threshold *= 1000

        return total
