class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        # 한 번의 연산으로 x를 1 줄이고 num을 1 늘리면 둘 사이가 2만큼 좁혀지므로, t번이면 num보다 2t만큼 큰 수까지 만날 수 있다
        # 시간 복잡도: O(1)
        return num + 2 * t
