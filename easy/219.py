class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 값마다 마지막으로 나온 인덱스를 기억해 두고, 같은 값이 다시 나왔을 때 그 거리가 k 이하인지 본다
        # 시간 복잡도: O(n)
        last_index = {}
        for i, num in enumerate(nums):
            if num in last_index and i - last_index[num] <= k:
                return True
            last_index[num] = i  # 앞으로 나올 같은 값과는 가장 최근 위치가 항상 가장 가깝다
        return False
