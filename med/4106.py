class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> List[List[str]]:
        # 왼쪽부터 훑다가 두 글자가 다른 칸을 만나면, 다시 같아지는 칸 직전까지 한 번에 건너뛰어 그 구간을 잘라 담는다. 끝까지 늘린 뒤에 자르므로 구간은 항상 최대 길이다
        # 시간 복잡도: O(n)
        n = len(s1)
        segments = []
        i = 0
        while i < n:
            if s1[i] == s2[i]:
                i += 1
                continue
            start = i
            while i < n and s1[i] != s2[i]:
                i += 1
            segments.append([s1[start:i], s2[start:i]])
        return segments
