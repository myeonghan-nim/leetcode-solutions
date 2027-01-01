class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        # 이어진 세 항의 합은 앞 두 항의 합이 셋째 항과 같으므로 셋째 항의 두 배다. 그래서 두 배가 n이 되는 피보나치 수가 있는지 찾는다
        # 시간 복잡도: O(log n)
        current, following = 1, 2
        while current * 2 < n:
            current, following = following, current + following
        return current * 2 == n
