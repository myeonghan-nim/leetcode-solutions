class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        # 1부터 n까지의 합에서 m의 배수의 합을 두 번 빼면, 배수가 아닌 수의 합에서 배수의 합을 뺀 값이 된다. 두 합 모두 등차수열 합 공식으로 구한다
        # 시간 복잡도: O(1)
        count = n // m
        return n * (n + 1) // 2 - m * count * (count + 1)
