class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        # 홀수 n개의 합은 n * n, 짝수 n개의 합은 n * (n + 1)이다. n과 n + 1은 공약수가 1뿐이므로 두 합의 최대공약수는 n이다
        # 시간 복잡도: O(1)
        return n
