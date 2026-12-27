class Solution:
    def countAsterisks(self, s: str) -> int:
        # '|'로 나누면 짝수 번째 조각(0, 2, 4, ...)이 막대 쌍의 바깥이므로, 그 조각들에 있는 '*'만 센다
        # 시간 복잡도: O(n)
        return sum(part.count("*") for part in s.split("|")[::2])
