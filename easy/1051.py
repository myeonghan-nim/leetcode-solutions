class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        # 키가 100 이하이므로 개수를 세어 정렬된 순서를 만들고, 원래 순서와 다른 자리의 수를 센다
        # 시간 복잡도: O(n)
        counts = [0] * 101
        for height in heights:
            counts[height] += 1
        expected = [height for height in range(101) for _ in range(counts[height])]
        return sum(a != b for a, b in zip(heights, expected))
