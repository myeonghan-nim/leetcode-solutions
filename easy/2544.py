class Solution:
    def alternateDigitSum(self, n: int) -> int:
        # 가장 앞자리부터 +, -, +, ... 순으로 부호를 붙여 더한다
        # 시간 복잡도: O(log n)
        return sum(int(digit) if i % 2 == 0 else -int(digit) for i, digit in enumerate(str(n)))
