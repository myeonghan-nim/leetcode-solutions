class Solution:
    def kthCharacter(self, k: int) -> str:
        # 0부터 센 위치에서 가장 높은 1비트를 끄면 복사해 온 원래 위치가 되고, 복사할 때마다 글자가 하나 밀린다. 그래서 k-1의 1비트 개수만큼 "a"에서 밀린다
        # 시간 복잡도: O(log k)
        return chr(ord("a") + (k - 1).bit_count())
