class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        # letter의 개수에 100을 먼저 곱한 뒤 길이로 나눈 몫을 구해, 소수점 아래를 버린 백분율을 얻는다
        # 시간 복잡도: O(n)
        return s.count(letter) * 100 // len(s)
