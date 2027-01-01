class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        # 어떤 값의 r번째 원소는 r번째 작업에서 빠져나간다. 그래서 (몇 번째로 나온 원소인지, 값)을 기준으로 정렬하면 답의 순서가 된다
        # 시간 복잡도: O(n log n)
        counts = Counter()
        keyed = []
        for num in nums:
            counts[num] += 1
            keyed.append((counts[num], num))
        return [num for _, num in sorted(keyed)]
