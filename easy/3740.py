class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        # 세 인덱스의 거리 합은 (가장 큰 인덱스 - 가장 작은 인덱스) * 2다. 그래서 같은 값이 연달아 나온 세 위치만 비교하면 된다
        # 시간 복잡도: O(n)
        positions = defaultdict(list)
        min_distance = inf
        for i, num in enumerate(nums):
            same = positions[num]
            same.append(i)
            if len(same) >= 3:
                min_distance = min(min_distance, 2 * (i - same[-3]))
        return min_distance if min_distance < inf else -1
