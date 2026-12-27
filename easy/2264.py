class Solution:
    def largestGoodInteger(self, num: str) -> str:
        # 답의 후보는 "999"부터 "000"까지 열 개뿐이므로, 큰 것부터 num에 들어 있는지 확인한다
        # 시간 복잡도: O(n)
        for digit in "9876543210":
            if digit * 3 in num:
                return digit * 3
        return ""
