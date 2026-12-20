class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        # 짝수를 먼저 모으고 홀수를 뒤에 이어 붙인다
        # 시간 복잡도: O(n)
        return [num for num in nums if num % 2 == 0] + [num for num in nums if num % 2]
