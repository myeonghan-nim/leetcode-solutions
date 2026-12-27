class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        # 길이가 k인 창을 한 칸씩 밀며 창 안의 흰 블록 수를 갱신하고, 그 최솟값을 구한다
        # 시간 복잡도: O(n)
        whites = blocks[:k].count("W")
        min_whites = whites
        for i in range(k, len(blocks)):
            whites += (blocks[i] == "W") - (blocks[i - k] == "W")
            min_whites = min(min_whites, whites)
        return min_whites
