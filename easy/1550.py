class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        # 홀수가 이어진 개수를 세다가 짝수를 만나면 0으로 되돌리고, 3이 되면 참이다
        # 시간 복잡도: O(n)
        streak = 0
        for num in arr:
            streak = streak + 1 if num % 2 else 0
            if streak == 3:
                return True
        return False
