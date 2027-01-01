class Solution:
    def minimumIndex(self, capacity: List[int], itemSize: int) -> int:
        # 물건이 들어가는 상자의 인덱스만 모아 용량이 가장 작은 것을 고른다. min은 용량이 같으면 먼저 나온 인덱스를 돌려준다
        # 시간 복잡도: O(n)
        fitting = (i for i, size in enumerate(capacity) if size >= itemSize)
        return min(fitting, key=lambda i: capacity[i], default=-1)
