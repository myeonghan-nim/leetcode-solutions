class Solution:
    def largeGroupPositions(self, s: str) -> List[List[int]]:
        # 같은 글자가 이어진 묶음의 시작을 기억해 두고, 묶음이 끝날 때 길이가 3 이상이면 시작과 끝 위치를 남긴다
        # 시간 복잡도: O(n)
        groups = []
        start = 0
        for i in range(len(s)):
            if i == len(s) - 1 or s[i] != s[i + 1]:
                if i - start + 1 >= 3:
                    groups.append([start, i])
                start = i + 1
        return groups
