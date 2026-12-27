class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        # target에 필요한 글자마다 s에 있는 개수를 필요한 개수로 나눈 몫을 구하면, 그중 가장 작은 값이 만들 수 있는 개수다
        # 시간 복잡도: O(n + m)
        available = Counter(s)
        return min(available[char] // count for char, count in Counter(target).items())
