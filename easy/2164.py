class Solution:
    def sortEvenOdd(self, nums: List[int]) -> List[int]:
        # 짝수 인덱스의 값은 오름차순으로, 홀수 인덱스의 값은 내림차순으로 따로 정렬해 제자리에 다시 넣는다
        # 시간 복잡도: O(n log n)
        nums[::2] = sorted(nums[::2])
        nums[1::2] = sorted(nums[1::2], reverse=True)
        return nums
