class Solution:
    def minimumSum(self, num: int) -> int:
        # 두 자리 수 둘로 나누고, 작은 숫자 둘을 십의 자리에, 큰 숫자 둘을 일의 자리에 두면 합이 가장 작다
        # 시간 복잡도: O(1)
        a, b, c, d = sorted(map(int, str(num)))
        return (a + b) * 10 + c + d
