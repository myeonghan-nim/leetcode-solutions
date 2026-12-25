class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        # s는 1로 시작하므로, 1의 구간이 하나 더 있으려면 0 다음에 1이 오는 "01"이 반드시 나온다
        # 시간 복잡도: O(n)
        return "01" not in s
