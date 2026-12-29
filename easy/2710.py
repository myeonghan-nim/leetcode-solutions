class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        # rstrip("0")으로 오른쪽 끝에 이어진 0을 모두 떼어 낸다
        # 시간 복잡도: O(n)
        return num.rstrip("0")
