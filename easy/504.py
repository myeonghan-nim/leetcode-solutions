class Solution:
    def convertToBase7(self, num: int) -> str:
        # 절댓값을 7로 나눈 나머지를 낮은 자리부터 모은 뒤 뒤집고, 음수면 부호를 붙인다
        # 시간 복잡도: O(log |num|)
        n = abs(num)
        digits = []
        while True:
            n, digit = divmod(n, 7)
            digits.append(str(digit))
            if not n:
                break
        return ("-" if num < 0 else "") + "".join(reversed(digits))
