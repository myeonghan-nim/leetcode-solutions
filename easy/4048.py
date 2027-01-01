class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        # 값마다 나온 위치를 모으고, 위치가 정확히 셋이면서 두 간격이 같은 값을 센다
        # 시간 복잡도: O(n)
        positions = defaultdict(list)
        for i, num in enumerate(nums):
            positions[num].append(i)
        return sum(len(p) == 3 and p[1] - p[0] == p[2] - p[1] for p in positions.values())
