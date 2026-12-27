class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        # 뒤집을 때 사라지는 것은 끝자리에 붙은 0뿐이므로, 0이거나 끝자리가 0이 아니면 두 번 뒤집어도 원래 수로 돌아온다
        # 시간 복잡도: O(1)
        return num == 0 or num % 10 != 0
