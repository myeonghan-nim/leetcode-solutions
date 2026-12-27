class Solution:
    def trafficSignal(self, timer: int) -> str:
        # 문제에 적힌 세 조건을 차례로 확인하고, 어디에도 해당하지 않으면 "Invalid"를 돌려준다
        # 시간 복잡도: O(1)
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
