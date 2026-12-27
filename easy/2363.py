class Solution:
    def mergeSimilarItems(self, items1: List[List[int]], items2: List[List[int]]) -> List[List[int]]:
        # 두 배열을 이어서 돌며 값마다 무게를 더하고, 값의 오름차순으로 꺼낸다
        # 시간 복잡도: O((n + m) log(n + m))
        weights = Counter()
        for value, weight in items1 + items2:
            weights[value] += weight
        return [[value, weights[value]] for value in sorted(weights)]
