class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        # 연속한 세 수에서 양 끝의 합이 가운데의 절반인 곳을 센다. 나눗셈 대신 양 끝의 합에 2를 곱해 비교하면 소수를 다루지 않아도 된다
        # 시간 복잡도: O(n)
        return sum((nums[i - 1] + nums[i + 1]) * 2 == nums[i] for i in range(1, len(nums) - 1))
