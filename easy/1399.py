class Solution:
    def countLargestGroup(self, n: int) -> int:
        # 1부터 n까지 자릿수 합이 같은 수끼리 묶어 묶음별 크기를 세고, 가장 큰 크기를 가진 묶음이 몇 개인지 센다
        # 시간 복잡도: O(n log n)
        sizes = list(Counter(sum(map(int, str(num))) for num in range(1, n + 1)).values())
        return sizes.count(max(sizes))
