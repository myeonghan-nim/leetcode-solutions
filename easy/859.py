class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        # 다른 위치가 정확히 두 곳이고 서로 엇갈려 같거나, 두 문자열이 같으면서 같은 글자가 두 번 이상 나와 그 둘을 바꿀 수 있어야 한다
        # 시간 복잡도: O(n)
        if len(s) != len(goal):
            return False
        if s == goal:
            return len(set(s)) < len(s)
        diffs = [(a, b) for a, b in zip(s, goal) if a != b]
        return len(diffs) == 2 and diffs[0] == diffs[1][::-1]
