class Solution:
    def findKDistantIndices(self, nums: List[int], key: int, k: int) -> List[int]:
        # key가 있는 자리 j마다 j - k부터 j + k까지가 답이다. 앞선 구간과 겹치는 부분을 두 번 넣지 않도록, 다음에 넣을 인덱스를 기억해 두고 거기서부터만 넣는다
        # 시간 복잡도: O(n)
        result = []
        next_index = 0
        for j, num in enumerate(nums):
            if num == key:
                start = max(next_index, j - k)
                next_index = min(len(nums), j + k + 1)
                result.extend(range(start, next_index))
        return result
