class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
        # 한 배열 안의 값은 서로 다르므로, 전체에서 나온 횟수가 배열의 수와 같은 값이 모든 배열에 들어 있는 값이다. n은 모든 배열 길이의 합이다
        # 시간 복잡도: O(n log n)
        counts = Counter(num for row in nums for num in row)
        return sorted(num for num, count in counts.items() if count == len(nums))
