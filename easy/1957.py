class Solution:
    def makeFancyString(self, s: str) -> str:
        # 결과의 마지막 두 글자가 지금 글자와 같으면 세 번 연속이 되므로 건너뛰고, 아니면 결과에 붙인다
        # 시간 복잡도: O(n)
        kept = []
        for ch in s:
            if len(kept) >= 2 and kept[-1] == kept[-2] == ch:
                continue
            kept.append(ch)
        return "".join(kept)
