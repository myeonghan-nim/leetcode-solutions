class Solution:
    def maximum69Number(self, num: int) -> int:
        # 가장 앞에 있는 6 하나를 9로 바꿀 때 수가 가장 크게 늘어난다
        # 시간 복잡도: O(log num)
        return int(str(num).replace("6", "9", 1))
