class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        # 글자가 다른 자리를 모은다. 다른 자리가 없거나, 정확히 두 곳이면서 두 자리의 글자가 서로 엇갈려 같아야 한 번의 교환으로 맞출 수 있다
        # 시간 복잡도: O(n)
        diffs = [(a, b) for a, b in zip(s1, s2) if a != b]
        return not diffs or (len(diffs) == 2 and diffs[0] == diffs[1][::-1])
