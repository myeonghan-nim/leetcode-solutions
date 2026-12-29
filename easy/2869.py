class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # 뒤에서부터 하나씩 꺼내며 k 이하인 수만 집합에 담고, 집합의 크기가 k가 되면 1부터 k까지 다 모은 것이다
        # 시간 복잡도: O(n)
        collected = set()
        operations = 0
        while len(collected) < k:
            operations += 1
            num = nums[-operations]
            if num <= k:
                collected.add(num)
        return operations
