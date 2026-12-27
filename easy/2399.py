class Solution:
    def checkDistances(self, s: str, distance: List[int]) -> bool:
        # 글자가 처음 나온 자리를 기억해 두고, 두 번째로 나왔을 때 두 자리 사이의 글자 수가 distance의 값과 같은지 확인한다
        # 시간 복잡도: O(n)
        first_index = {}
        for i, char in enumerate(s):
            if char not in first_index:
                first_index[char] = i
            elif i - first_index[char] - 1 != distance[ord(char) - ord("a")]:
                return False
        return True
