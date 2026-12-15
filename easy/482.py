class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        # 대시를 지우고 대문자로 바꾼 뒤, 길이를 k로 나눈 나머지만큼을 첫 그룹으로 떼고 남은 글자는 k개씩 나눈다. 나머지가 0이면 첫 그룹도 k개다
        # 시간 복잡도: O(n)
        chars = s.replace('-', '').upper()
        first = len(chars) % k or k
        groups = [chars[:first]] + [chars[i : i + k] for i in range(first, len(chars), k)]
        return '-'.join(groups)
