class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        # s를 두 번 이어 붙이면 s를 회전한 모든 문자열이 그 안에 들어 있다
        # 시간 복잡도: O(n)
        return len(s) == len(goal) and goal in s + s
