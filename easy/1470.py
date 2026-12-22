class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # 앞쪽 절반과 뒤쪽 절반에서 같은 순번의 수를 하나씩 번갈아 꺼내 놓는다
        # 시간 복잡도: O(n)
        result = []
        for x, y in zip(nums[:n], nums[n:]):
            result += [x, y]
        return result
