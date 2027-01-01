class Solution:
    def countMonobit(self, n: int) -> int:
        # 조건에 맞는 수는 0, 1, 3, 7처럼 2^k - 1 꼴뿐이다. 2^k가 n + 1 이하인 k의 개수를 세면 되고, 이는 n + 1의 비트 길이와 같다
        # 시간 복잡도: O(1)
        return (n + 1).bit_length()
