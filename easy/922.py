class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        # 짝수 칸에 홀수가 있으면, 홀수 칸을 앞에서부터 훑어 처음 만나는 짝수와 바꾼다
        # 시간 복잡도: O(n)
        odd_index = 1
        for even_index in range(0, len(nums), 2):
            if nums[even_index] % 2:
                while nums[odd_index] % 2:
                    odd_index += 2
                nums[even_index], nums[odd_index] = nums[odd_index], nums[even_index]
        return nums
