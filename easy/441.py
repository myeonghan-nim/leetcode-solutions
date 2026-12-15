class Solution:
    def arrangeCoins(self, n: int) -> int:
        # k줄을 채우려면 동전이 k(k + 1) / 2개 필요하므로, 이 값이 n 이하인 가장 큰 k를 근의 공식으로 구한다. isqrt는 정수 제곱근이라 부동소수점 오차가 없다
        # 시간 복잡도: O(log n)
        return (isqrt(8 * n + 1) - 1) // 2
