class Solution:
    def minMergedInteger(self, nums: List[int]) -> int:
        # 짝수 인덱스의 수와 바로 뒤의 수를 짝지어 문자열로 이어 붙이고, 정수로 바꿔 가장 작은 값을 찾는다. d는 수의 자릿수다
        # 시간 복잡도: O(n·d)
        return min(int(f"{first}{second}") for first, second in zip(nums[::2], nums[1::2]))
