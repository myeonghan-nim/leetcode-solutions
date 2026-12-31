class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        # 숫자마다 횟수를 센 뒤 (횟수, 숫자)가 가장 작은 것을 고른다. 횟수가 같으면 작은 숫자가 뽑힌다
        # 시간 복잡도: O(log n)
        counts = Counter(str(n))
        return int(min(counts, key=lambda digit: (counts[digit], digit)))
