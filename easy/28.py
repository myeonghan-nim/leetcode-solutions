class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # KMP. needle의 각 접두사에서 '접두사이면서 접미사인 가장 긴 길이'를 미리 구해 두고, 불일치가 나면 haystack은 되돌리지 않고 needle 쪽 위치만 그 길이로 물린다
        # 시간 복잡도: O(n + m)
        failure = [0] * len(needle)
        matched = 0
        for i in range(1, len(needle)):
            while matched and needle[i] != needle[matched]:
                matched = failure[matched - 1]
            if needle[i] == needle[matched]:
                matched += 1
            failure[i] = matched

        matched = 0
        for i, char in enumerate(haystack):
            while matched and char != needle[matched]:
                matched = failure[matched - 1]
            if char == needle[matched]:
                matched += 1
            if matched == len(needle):
                return i - matched + 1

        return -1
