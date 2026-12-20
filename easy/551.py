class Solution:
    def checkRecord(self, s: str) -> bool:
        # 결석은 2번 미만이어야 하고, 3일 이상 연속 지각은 "LLL"이 부분 문자열로 들어 있는 것과 같으므로 "LLL"이 없어야 한다
        # 시간 복잡도: O(n)
        return s.count("A") < 2 and "LLL" not in s
