class Solution:
    def findLatestTime(self, s: str) -> str:
        # 자리마다 넣을 수 있는 가장 큰 숫자를 넣는다. 시의 십의 자리는 일의 자리가 0, 1, ?일 때만 1이 될 수 있고, 시의 일의 자리는 십의 자리가 1이면 1, 0이면 9까지 된다
        # 시간 복잡도: O(1)
        chars = list(s)
        if chars[0] == "?":
            chars[0] = "1" if chars[1] in "?01" else "0"
        if chars[1] == "?":
            chars[1] = "1" if chars[0] == "1" else "9"
        if chars[3] == "?":
            chars[3] = "5"
        if chars[4] == "?":
            chars[4] = "9"
        return "".join(chars)
