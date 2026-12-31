class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        # s의 글자는 모두 다르므로 글자마다 위치를 하나씩 적어 두고, t를 훑으며 두 위치의 차이를 더한다
        # 시간 복잡도: O(n)
        positions = {char: i for i, char in enumerate(s)}
        return sum(abs(positions[char] - i) for i, char in enumerate(t))
