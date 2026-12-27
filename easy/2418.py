class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        # 키와 이름을 짝지어 키가 큰 순으로 정렬한 뒤 이름만 꺼낸다. 키는 모두 달라 이름까지 비교하는 일은 없다
        # 시간 복잡도: O(n log n)
        return [name for _, name in sorted(zip(heights, names), reverse=True)]
