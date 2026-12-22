class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        # 수마다 나온 횟수를 세고, 횟수들을 집합에 담아도 개수가 줄지 않으면 횟수가 모두 다르다
        # 시간 복잡도: O(n)
        occurrences = Counter(arr).values()
        return len(occurrences) == len(set(occurrences))
