class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        # 문자열로 바꿔 첫 숫자가 x가 아닌지, 그리고 x가 들어 있는지 확인한다
        # 시간 복잡도: O(log n)
        digits = str(n)
        target = str(x)
        return digits[0] != target and target in digits
