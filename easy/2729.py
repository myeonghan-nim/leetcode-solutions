class Solution:
    def isFascinating(self, n: int) -> bool:
        # n, 2n, 3n을 이어 붙인 문자열을 정렬했을 때 "123456789"와 같으면 1부터 9까지가 정확히 한 번씩 들어 있다
        # 시간 복잡도: O(1)
        return "".join(sorted(f"{n}{2 * n}{3 * n}")) == "123456789"
