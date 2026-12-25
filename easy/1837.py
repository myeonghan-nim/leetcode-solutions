class Solution:
    def sumBase(self, n: int, k: int) -> int:
        # n을 k로 나눈 나머지가 k진법의 가장 낮은 자릿수이므로, n이 0이 될 때까지 k로 나누며 나머지를 더한다
        # 시간 복잡도: O(log n)
        total = 0
        while n:
            n, digit = divmod(n, k)
            total += digit
        return total
