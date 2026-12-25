class Solution:
    def countTriples(self, n: int) -> int:
        # a와 b를 모두 정해 보고, a² + b²의 정수 제곱근 c가 n 이하이면서 제곱했을 때 정확히 그 합이 되는 경우를 센다
        # 시간 복잡도: O(n²)
        count = 0
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                square_sum = a * a + b * b
                c = isqrt(square_sum)
                if c <= n and c * c == square_sum:
                    count += 1
        return count
