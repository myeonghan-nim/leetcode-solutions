class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        # arr1의 개수를 세어 arr2 순서대로 개수만큼 꺼내 놓고, arr2에 없는 수는 오름차순으로 뒤에 붙인다
        # 시간 복잡도: O(n log n)
        counts = Counter(arr1)
        result = []
        for num in arr2:
            result.extend([num] * counts.pop(num))
        return result + sorted(counts.elements())
