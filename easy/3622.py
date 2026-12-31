class Solution:
    def checkDivisibility(self, n: int) -> bool:
        # 자릿수의 합과 곱을 구해 더한 값으로 n이 나누어 떨어지는지 본다. n이 양수라 자릿수의 합이 1 이상이므로 0으로 나누는 일은 없다
        # 시간 복잡도: O(log n)
        digits = list(map(int, str(n)))
        return n % (sum(digits) + prod(digits)) == 0
