class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        # 수를 자리별 숫자로 나눠 곱과 합을 각각 구한 뒤 뺀다
        # 시간 복잡도: O(log n)
        digits = [int(digit) for digit in str(n)]
        return prod(digits) - sum(digits)
