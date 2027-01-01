class Solution:
    def residuePrefixes(self, s: str) -> int:
        # 글자를 하나씩 집합에 넣으며, 집합의 크기가 접두사 길이를 3으로 나눈 나머지와 같은 순간을 센다
        # 시간 복잡도: O(n)
        seen = set()
        count = 0
        for length, char in enumerate(s, 1):
            seen.add(char)
            if len(seen) == length % 3:
                count += 1
        return count
