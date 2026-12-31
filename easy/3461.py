class Solution:
    def hasSameDigits(self, s: str) -> bool:
        # 두 자리가 남을 때까지 이웃한 두 숫자의 합을 10으로 나눈 나머지로 줄을 새로 만든다
        # 시간 복잡도: O(n²)
        digits = list(map(int, s))
        while len(digits) > 2:
            digits = [(left + right) % 10 for left, right in zip(digits, digits[1:])]
        return digits[0] == digits[1]
