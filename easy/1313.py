class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        # 두 칸씩 묶어 앞의 수를 횟수로, 뒤의 수를 값으로 읽어 그만큼 이어 붙인다. L은 결과의 길이다
        # 시간 복잡도: O(n + L)
        result = []
        for i in range(0, len(nums), 2):
            result.extend([nums[i + 1]] * nums[i])
        return result
