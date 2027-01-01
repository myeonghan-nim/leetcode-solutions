class Solution:
    def removeZeros(self, n: int) -> int:
        # 문자열로 바꿔 0을 모두 지우고 다시 정수로 바꾼다. n은 양수라 지운 뒤에도 숫자가 하나는 남는다
        # 시간 복잡도: O(log n)
        return int(str(n).replace("0", ""))
