class Solution:
    def equalFrequency(self, word: str) -> bool:
        # 글자 종류는 많아야 26가지이므로, 종류마다 하나를 지워 보고 남은 글자들의 횟수가 모두 같은지 확인한다
        # 시간 복잡도: O(n)
        counts = Counter(word)
        for char in counts:
            counts[char] -= 1
            # 횟수가 0이 된 글자는 문자열에 없는 글자이므로 비교에서 뺀다
            if len({count for count in counts.values() if count}) == 1:
                return True
            counts[char] += 1
        return False
