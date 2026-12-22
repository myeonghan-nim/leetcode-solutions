class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        # balloon에는 l과 o가 두 번씩 들어가므로 그 둘은 개수를 반으로 치고, 다섯 글자 중 가장 모자란 글자가 만들 수 있는 횟수다
        # 시간 복잡도: O(n)
        counts = Counter(text)
        return min(counts["b"], counts["a"], counts["l"] // 2, counts["o"] // 2, counts["n"])
