class Solution:
    def minTimeToType(self, word: str) -> int:
        # 글자마다 치는 데 1초가 들고, 포인터는 원형 자판에서 시계 방향과 반시계 방향 중 가까운 쪽으로 옮긴다
        # 시간 복잡도: O(n)
        seconds = len(word)
        pointer = "a"
        for ch in word:
            distance = abs(ord(ch) - ord(pointer))
            seconds += min(distance, 26 - distance)
            pointer = ch
        return seconds
