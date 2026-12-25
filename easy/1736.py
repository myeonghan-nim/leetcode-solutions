class Solution:
    def maximumTime(self, time: str) -> str:
        # 가려진 자리마다 넣을 수 있는 가장 큰 숫자를 고른다. 시의 두 자리는 서로의 값에 따라 상한이 달라진다
        # 시간 복잡도: O(1)
        digits = list(time)
        if digits[0] == "?":
            digits[0] = "2" if digits[1] in "?0123" else "1"
        if digits[1] == "?":
            digits[1] = "3" if digits[0] == "2" else "9"
        if digits[3] == "?":
            digits[3] = "5"
        if digits[4] == "?":
            digits[4] = "9"
        return "".join(digits)
