class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        # n과의 차이가 k 이하인 양의 정수를 모두 확인해, n과 겹치는 비트가 없는 수만 더한다
        # 시간 복잡도: O(k)
        return sum(x for x in range(max(1, n - k), n + k + 1) if n & x == 0)
