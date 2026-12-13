class Solution:
    def addDigits(self, num: int) -> int:
        # 자릿수 합은 9로 나눈 나머지를 보존하므로, 답은 디지털 루트 1 + (num - 1) % 9이고 0만 따로 0이다
        # 시간 복잡도: O(1)
        return 1 + (num - 1) % 9 if num else 0
