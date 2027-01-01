class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        # 뒤에서부터 오른쪽 원소의 합을 쌓아 가며 비교한다. 나눗셈 대신 양변에 오른쪽 원소의 수를 곱해 정수끼리 비교한다
        # 시간 복잡도: O(n)
        count = 0
        right_sum = 0
        for right_count, num in enumerate(reversed(nums)):
            if num * right_count > right_sum:  # 맨 오른쪽 원소는 0 > 0이 되어 저절로 빠진다
                count += 1
            right_sum += num
        return count
