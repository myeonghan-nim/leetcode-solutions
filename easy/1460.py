class Solution:
    def canBeEqual(self, target: list[int], arr: list[int]) -> bool:
        # 길이 2짜리 구간을 뒤집으면 이웃한 두 수가 자리를 바꾸므로 어떤 순서든 만들 수 있어, 두 배열에 든 수의 개수만 같으면 된다
        # 시간 복잡도: O(n)
        return Counter(target) == Counter(arr)
