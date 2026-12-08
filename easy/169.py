class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # 보이어-무어 투표: 서로 다른 두 수를 짝지어 지워 나가도 절반을 넘는 수는 끝까지 남으므로, 마지막 후보가 답이다
        # 시간 복잡도: O(n)
        candidate, count = nums[0], 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate
