class Solution:
    def countOppositeParity(self, nums: List[int]) -> List[int]:
        # 뒤에서부터 훑으며 지금까지 나온 짝수와 홀수의 수를 세어 두면, 홀짝이 다른 쪽의 수가 곧 점수다
        # 시간 복잡도: O(n)
        answer = [0] * len(nums)
        parity_counts = [0, 0]
        for i in range(len(nums) - 1, -1, -1):
            parity = nums[i] % 2
            answer[i] = parity_counts[1 - parity]
            parity_counts[parity] += 1
        return answer
